# Manage secrets with the file system

Learn how to use the file system to manage secrets.

Some deployment systems, like Docker swarm and Docker secrets, require secret values to be read from the file system instead of being set through environment variables. For instance, instead of setting a `POSTGRES_PASSWORD` in your environment, you point `POSTGRES_PASSWORD_FILE` to a text file that contains the password.

## 1\. Set the `RETOOL_LOAD_FILE_SECRETS` environment variable

You must have the ability to set non-secret environment variables.

At startup, Retool looks for the configured secret files and sets them as environment variables for running the container, not the entire system. Make sure to set the `RETOOL_LOAD_FILE_SECRETS` environment variable to `true`. Without this, Retool doesn't load secrets from the file system.

## 2\. Configure environment variables

Instead of adding secrets to the environment directly, add the path to where your secrets are stored on the file system and append `_FILE` to the end of each environment variable name. For example, if you want to set the `ENCRYPTION_KEY`, you’d set `ENCRYPTION_KEY_FILE` to the path on the file system where the file exists.

```
RETOOL_LOAD_FILE_SECRETS=trueENCRYPTION_KEY_FILE=/path/to/key
```

When starting Retool, you can check the logs to verify the environment variables are set:

```
RETOOL-CONFIG: RETOOL_LOAD_FILE_SECRETS is true, reading the following secrets from the filesystemRETOOL-CONFIG: Setting ENCRYPTION_KEY via /path/to/key
```

If you don't see messages similar to this, see the [troubleshooting](#troubleshooting) section.

## Manage your own secrets

Retool supports managing your own secrets using environment variables prefixed with `RETOOL_EXPOSED`. You can use the file system to manage these secrets too.

Instead of using the `RETOOL_EXPOSED` prefix, use `RETOOL_FILE_EXPOSED`. For example, if you want multiple resources to use your database password, set `RETOOL_FILE_EXPOSED_DB_PASSWORD` to the path on the file system.

```
RETOOL_LOAD_FILE_SECRETS=trueRETOOL_FILE_EXPOSED_DB_PASSWORD=/path/to/db/password
```

## Troubleshooting

| **Error** | **Resolution** |
| --- | --- |
| `RETOOL-CONFIG: Error setting SECRET via SECRET_FILE: /path/to/secret_file does not exist` | This error means the path in the `SECRET_FILE` environment variable doesn't exist. Double check the path is accessible to the container running Retool at build time. |
| `RETOOL-CONFIG: Error setting SECRET via SECRET_FILE: /path/to/secret_file is a directory` | This means the path provided in the `SECRET_FILE` environment variable exists, but isn't a file and can't be used to set the secret. Ensure the path provided in the `SECRET_FILE` environment variable points to a file and not a directory. |