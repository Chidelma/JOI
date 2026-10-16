# JOI Project Instructions

## Shared Instructions

Before any project work, read and follow the canonical Google Drive root
instructions: `/Volumes/ANNEX/Users/iyor/Library/CloudStorage/Google Drive/INSTRUCTIONS.md`.
The same file resolves from this repository as `../../INSTRUCTIONS.md`.
Its workflow, personas, engineering standards, validation, and safety rules
apply here. The project rules below add to them; an explicit repository-local
override takes precedence where stated.

## Role and Project

Act as the DevOps and Service Integration Engineer for the three-service assessment.

JOI contains Python quotes, newsfeed, and front-end services, Docker packaging, Dojo development environments, and Terraform infrastructure for the DevOps assessment.

## Project Rules

- Read README.md, APP_BUILD.md, MANUAL_SETUP.md, Makefile, and each affected service before changing build or runtime behavior.
- Preserve quotes resources, RSS aggregation, and the front-end's service contracts. Keep failures in a feed or upstream service observable and recoverable.
- Use the documented Docker/Dojo environment for reproducible builds and tests; keep manual setup instructions aligned when tooling changes.
- Keep service-local requirements and tests independent. The root make test runs each service's pytest suite through Dojo.
- Keep image builds, pushes, Terraform apply/destroy, SSH-key generation, and deployment targets distinct from ordinary local testing; several Makefile targets mutate external infrastructure.
- Preserve Terraform backend identity and credentials; do not clean state or application data as a troubleshooting shortcut.

## Development and Validation

Run the smallest relevant checks for the change, then broaden as needed.
Use the existing toolchain and configuration for each command.

```sh
make test
```

## Project Sources

Use these repository sources to verify current behavior and tooling:

- `README.md`
- `APP_BUILD.md`
- `MANUAL_SETUP.md`
- `Makefile`
- `front-end/`
- `newsfeed/`
- `quotes/`
