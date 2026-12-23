# JOI: DevOps Assessment

An exercise in DevOps: three small Python (Flask) services, their Docker images and the Terraform code that runs them on AWS.

**State:** a sample project, not a running product. The unit and integration tests of the three services pass locally. The Docker and Terraform steps were not run for the latest changes, and `make` targets that start with `news`, `base`, `backend-support`, `push` or `deploy` change a real AWS account.

This project contains three services:

* `quotes` which serves a random quote from `quotes/resources/quotes.json`
* `newsfeed` which aggregates several RSS feeds together
* `front-end` which calls the two previous services and displays the results.

The services are provided as docker images. This README documents the steps to build the images and provision the infrastructure for the services.

# Run it locally

You need Python 3. Use one terminal for each service, and one virtual environment per service.

```sh
cd quotes && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python -m flask run --port 8082
```

```sh
cd newsfeed && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && NEWSFEED_SERVICE_TOKEN="<your-token>" .venv/bin/python -m flask run --port 8081
```

```sh
cd front-end && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && NEWSFEED_SERVICE_TOKEN="<your-token>" .venv/bin/python -m flask run --port 8080
```

Then open http://localhost:8080. The newsfeed service reads public RSS feeds, so it needs a network.

# Test it

Run in each service folder, after the install step above:

```sh
.venv/bin/python -m pytest tests
```

`make test` runs the same tests inside Dojo.

# Contributing and licence

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). The licence is [Creative Commons BY-NC-SA 3.0](LICENSE): no commercial use, and changed versions keep the same licence.

# Development and operations tools setup

There are 2 options for getting the right tools on developer's laptop:
 * **quick** leverage Docker+Dojo. Requires only to install docker and dojo on your laptop.
 * **manual** requires to install all tools manually

 The rest of this file describes the quick way, please refer to [MANUAL_SETUP.md](MANUAL_SETUP.md) for the other option.

## Docker+Dojo setup

We can leverage docker to define required build and operations dependencies by referencing docker images.

[Dojo](https://github.com/kudulab/dojo) is a similar tool to [batect](https://github.com/charleskorn/batect/). It is just a wrapper around docker commands to bring up a well-defined development environment in containers.

This is the recommended approach as it enforces consistency between CI setup and the tools used by developers.

Assuming you already have a working docker, you can install dojo

**On OSX** with:

```sh
brew install kudulab/homebrew-dojo-osx/dojo
```

**On Linux** with:

```sh
DOJO_VERSION=0.8.0
wget -O dojo https://github.com/kudulab/dojo/releases/download/${DOJO_VERSION}/dojo_linux_amd64
sudo mv dojo /usr/local/bin
sudo chmod +x /usr/local/bin/dojo
```

This project is also using `make`, so ensure that you have that on your PATH too.

## Dojo & Git

Along with a lot of other things, dojo leverages git configuration of the host system.

The git binary that's included in the dojo image is complied with `gnutls`.

If you have your git configuration's (`.gitconfig`) http ssl backend set to `openssl` it will cause terraform module initializaition issues:

```
│ error downloading
│ /usr/bin/git exited with 128: Cloning into
│ fatal: Unsupported SSL backend 'openssl'. Supported SSL backends:
│       gnutls
│ .
```

Best option is to unset this configuration for the interview:

```
[http]
  sslBackend
```

# Infrastructure setup

This is a multi-step guide to setup some base infrastructure, and then, on top of it, the test environment for the newsfeed application.

## Base infrastructure setup

With an assumption that we have a new, empty AWS account, we need to provision some base infrastructure just one time.
These steps will provision:
 * terraform backend in S3 bucket and locking with DynamoDB
 * a minimal VPC with 2 subnets
 * ECR repositories for docker images

### Setup aws credentials
The interviewer will send you an email with AWS credentials, which you should export in your shell.

```sh
export CODE_PREFIX=****
export AWS_SECRET_ACCESS_KEY=****
export AWS_ACCESS_KEY_ID=****
export TF_VAR_newsfeed_service_token="<your-token>"
```

Now run:

```sh
source randomize.sh && randomize
make backend-support.infra
make base.infra
```

## Build docker images

Artifacts from previous stage will be packaged into docker images, then pushed to ECR.

Each application has its own image. Individual image can be built with:

```sh
make <app-name>.docker
# for example:
make front-end.docker
```

But you can build all images at once with

```sh
make docker
```

## Push docker images

Before applications can be deployed on AWS, the docker images have to be pushed:

```sh
make push
```

## Provision services

Then, we can provision the backend and front-end services:

```sh
make news.infra
```

Terraform will print the output with URL of the front_end server, e.g.

```
Outputs:

frontend_url = http://34.244.219.156:8080
```

## Delete services

To delete the deployment provisioned by terraform, run following commands:

```sh
make news.deinfra
```
