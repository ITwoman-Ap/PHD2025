include .env
export

export TF_VAR_iam_token=$(shell yc iam create-token)
INFRA_DIR := terraform

_bootstrap_infrastructure: infra_init infra_validate infra_plan infra_apply env_to_github

infra_init:
		@cd $(INFRA_DIR) && terraform init \
  			-backend-config="bucket=$(TF_VAR_backend_bucket)" \
  			-backend-config="access_key=$(TF_VAR_backend_access_key)" \
  			-backend-config="secret_key=$(TF_VAR_backend_secret_key)"

infra_validate:
		cd $(INFRA_DIR) && terraform validate

infra_plan:
		cd $(INFRA_DIR) &&  TF_DEBUG=True terraform plan

infra_apply:
		cd $(INFRA_DIR) && terraform apply -auto-approve

env_to_github:
		uv run bin/create_github_secrets.py


destroy:
	@read -p "Are you sure you want to destroy everything? [y/N] " confirm; \
	if [ "$$confirm" = "y" ] || [ "$$confirm" = "Y" ]; then \
		echo "Destroying..."; \
		cd $(INFRA_DIR) && \
		terraform destroy -auto-approve ; \
	else \
		echo "Aborted."; \
	fi

tests:
	uv run ./bin/git_pre-push_cloud_functions_tests.sh
	uv run tests_e2e/test_qa_comparison.py

_set_hooks:
	ln -s ../../bin/pre-push .git/hooks/pre-push
	ln -s ../../bin/pre-commit .git/hooks/pre-commit
