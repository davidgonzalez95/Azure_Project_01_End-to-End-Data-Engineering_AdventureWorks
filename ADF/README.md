# Azure Data Factory resources

These JSON files follow the layout that Azure Data Factory uses with Git integration
(`linkedService/`, `dataset/`, `pipeline/`, `dataflow/`, `trigger/`), so the factory can be recreated by
connecting a Data Factory to this folder (Manage > Git configuration > root folder `/ADF`) or by importing
each resource.

**They were rebuilt from the screenshots in `Pictures/`, not exported from the original factory.** Activity
names, datasets, parameters and paths match the screenshots. Values that the screenshots do not show, or that
are environment-specific, are placeholders in angle brackets (`<storage-account>`, `<cluster-id>`...). Fill
them in for your own subscription. Secrets are never stored here: use Managed Identity or Azure Key Vault.
