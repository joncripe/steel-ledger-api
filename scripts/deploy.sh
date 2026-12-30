set -euo pipefail

cluster="steel-ledger-$ENVIRONMENT"
service="$cluster-api"

service_value() {
  aws ecs describe-services --cluster "$cluster" --services "$service" --query "services[0].$1" "${@:2}"
}

echo "Registering $IMAGE"
definition=$(aws ecs describe-task-definition --task-definition "$service" --query taskDefinition --output json |
  jq --arg image "$IMAGE" '
    del(.taskDefinitionArn, .revision, .status, .requiresAttributes, .compatibilities, .registeredAt, .registeredBy)
    | (.containerDefinitions[] | select(.name == "api") | .image) = $image')
revision=$(aws ecs register-task-definition --cli-input-json "$definition" \
  --query taskDefinition.taskDefinitionArn --output text)

echo "Migrating with $revision"
started=$(aws ecs run-task --cluster "$cluster" --task-definition "$revision" --launch-type FARGATE \
  --network-configuration "$(service_value networkConfiguration --output json)" \
  --overrides '{"containerOverrides": [{"name": "api", "command": ["alembic", "upgrade", "head"]}]}' \
  --output json)
migration=$(jq -r '.tasks[0].taskArn // empty' <<< "$started")
if [ -z "$migration" ]; then
  echo "::error::AWS didn't start the migration, so nothing was deployed: $(jq -c .failures <<< "$started")"
  exit 1
fi
aws ecs wait tasks-stopped --cluster "$cluster" --tasks "$migration"
stopped=$(aws ecs describe-tasks --cluster "$cluster" --tasks "$migration" --query 'tasks[0]' --output json)
if [ "$(jq '.containers[0].exitCode' <<< "$stopped")" != 0 ]; then
  echo "::error::The migration failed, so nothing was deployed: $(jq -r .stoppedReason <<< "$stopped"). Any logs are in CloudWatch, /ecs/$service."
  exit 1
fi

echo "Deploying $revision"
aws ecs update-service --cluster "$cluster" --service "$service" --task-definition "$revision" > /dev/null
aws ecs wait services-stable --cluster "$cluster" --services "$service"
if [ "$(service_value taskDefinition --output text)" != "$revision" ]; then
  echo "::error::The new version didn't start, so ECS went back to the old one."
  exit 1
fi
