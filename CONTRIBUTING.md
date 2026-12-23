# Contributing

1. Make a branch from `develop`, named `feat/<name>` or `fix/<name>`.
2. Write the test first, then the change.
3. Run the tests of each service you changed (see "Test it" in the [README](README.md)).
4. Open a pull request into `develop`. Releases go from `develop` through `release/<version>` into `main`.

Do not force push. Do not commit passwords, tokens, keys or Terraform state.

Do not run the Terraform or push targets to check a change unless the AWS account is yours.

Contributions are under the licence of the project, [Creative Commons BY-NC-SA 3.0](LICENSE).
