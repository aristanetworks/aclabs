CURRENT_DIR := $(shell pwd)
PYTHON ?= python3
ANTA_CATALOG ?= validation/tests/all.yml

# Workshop workflows must retain build/deploy order even with make -j.
.NOTPARALLEL:

.PHONY: help
help: ## Display help message
	@grep -E '^[0-9a-zA-Z_-]+\.*[0-9a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

.PHONY: start
start: ## Deploy the lab
	sudo containerlab deploy --debug --topo $(CURRENT_DIR)/clab/topology.clab.yml --max-workers 10 --timeout 5m --reconfigure

.PHONY: stop
stop: ## Destroy the lab
	sudo containerlab destroy --debug --topo $(CURRENT_DIR)/clab/topology.clab.yml --cleanup

.PHONY: inspect
inspect: ## Inspect the lab
	@sudo containerlab inspect --topo $(CURRENT_DIR)/clab/topology.clab.yml
	@echo ""
	@echo "You can check the lab status, hostnames and management addresses above."
	@echo "To connect to a lab device use \`ssh arista@<hostname>\` and password \`arista\`."

########################################################
# Site 1
########################################################

.PHONY: build-site-1
build-site-1: ## Build Configs
	ansible-playbook playbooks/build.yml -i sites/site_1/inventory.yml -e "target_hosts=SITE1_FABRIC"

.PHONY: deploy-site-1
deploy-site-1: ## Deploy Configs via eAPI
	ansible-playbook playbooks/deploy.yml -i sites/site_1/inventory.yml -e "target_hosts=SITE1_FABRIC"

.PHONY: validate-site-1
validate-site-1: ## Validate network state
	ansible-playbook playbooks/validate.yml -i sites/site_1/inventory.yml -e "target_hosts=SITE1_FABRIC"

########################################################
# Site 2
########################################################

.PHONY: build-site-2
build-site-2: ## Build Configs
	ansible-playbook playbooks/build.yml -i sites/site_2/inventory.yml -e "target_hosts=SITE2_FABRIC"

.PHONY: deploy-site-2
deploy-site-2: ## Deploy Configs via eAPI
	ansible-playbook playbooks/deploy.yml -i sites/site_2/inventory.yml -e "target_hosts=SITE2_FABRIC"

.PHONY: validate-site-2
validate-site-2: ## Validate network state
	ansible-playbook playbooks/validate.yml -i sites/site_2/inventory.yml -e "target_hosts=SITE2_FABRIC"

########################################################
# Build and deploy all sites
########################################################

.PHONY: all
all: ## Build both sites, then deploy both sites
	$(MAKE) build-site-1 build-site-2
	$(MAKE) deploy-site-1 deploy-site-2

########################################################
# Validation workshop
########################################################

.PHONY: prepare-validation
prepare-validation: ## Reset workshop inputs and inventories to the completed Day 0 checkpoint
	$(PYTHON) scripts/prepare_validation.py

.PHONY: validation-ready
validation-ready: ## Prepare, build, and deploy the completed Day 0 fabric for validation
	$(MAKE) prepare-validation
	$(MAKE) build-site-1 build-site-2
	$(MAKE) deploy-site-1 deploy-site-2
	$(MAKE) anta-inv-site-1 anta-inv-site-2

.PHONY: anta-inv-site-1
anta-inv-site-1: ## Generate the Site 1 ANTA inventory (replaces existing tags)
	anta get from-ansible --ansible-inventory sites/site_1/inventory.yml --ansible-group SITE1_FABRIC --output sites/site_1/anta_inventory.yml --overwrite

.PHONY: anta-inv-site-2
anta-inv-site-2: ## Generate the Site 2 ANTA inventory (replaces existing tags)
	anta get from-ansible --ansible-inventory sites/site_2/inventory.yml --ansible-group SITE2_FABRIC --output sites/site_2/anta_inventory.yml --overwrite

.PHONY: anta-site-1
anta-site-1: ## Run the workshop ANTA catalog against Site 1
	ANTA_USERNAME="$${ANTA_USERNAME:-$${LABUSERNAME:-arista}}" ANTA_PASSWORD="$${ANTA_PASSWORD:-$${LABPASSPHRASE:-arista}}" anta nrfu -i sites/site_1/anta_inventory.yml -c $(ANTA_CATALOG) table

.PHONY: anta-site-2
anta-site-2: ## Run the workshop ANTA catalog against Site 2
	ANTA_USERNAME="$${ANTA_USERNAME:-$${LABUSERNAME:-arista}}" ANTA_PASSWORD="$${ANTA_PASSWORD:-$${LABPASSPHRASE:-arista}}" anta nrfu -i sites/site_2/anta_inventory.yml -c $(ANTA_CATALOG) table

########################################################
# YAML fundamentals
########################################################

.PHONY: build-yaml
build-yaml: ## Build the YAML workshop's Site 1 data locally
	ansible-playbook playbooks/build.yml -i fundamentals/yaml/inventory.yml -e "target_hosts=SITE1_FABRIC"

.PHONY: check-yaml
check-yaml: ## Check the YAML workshop's Site 1 data locally
	python3 -c 'from pathlib import Path; import yaml; [yaml.safe_load(p.read_text()) for p in Path("fundamentals/yaml/group_vars").glob("*.yml")]; print("YAML syntax is valid")'

########################################################
# Optional AVD and third-party integrations module
########################################################

.PHONY: build-integrations
build-integrations: ## Render the third-party transit configuration from AVD data
	ansible-playbook integrations/playbooks/build.yml -i sites/core/inventory.yml -e "target_hosts=CORE"

.PHONY: deploy-integrations
deploy-integrations: ## Apply the reviewed third-party configuration to the lab container
	ansible-playbook integrations/playbooks/deploy.yml -i sites/core/inventory.yml -e "target_hosts=CORE"
