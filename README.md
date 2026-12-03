# conda-otel

A [conda](https://docs.conda.io) plugin that collects data about `conda install` and sends it to provider packages. It is vendor-neutral.

> **Status:** proof of concept. Do not use in production.

## Telemetry settings

The global `conda_otel` setting defaults to `true`.
To stop collecting and sending events for all providers, set it to `false` in `.condarc`:

```yaml
plugins:
  conda_otel: false
```
It can also be disabled from the command-line:
```
conda config --set plugins.conda_otel false
```

If no providers are enabled, `conda-otel` does not collect events.

Installing a provider enables it by default. Each provider can offer a setting to turn it off separately.

Use `.condarc` to turn off telemetry. `OTEL_SDK_DISABLED=true`, in any letter case,
also stops collection and sending. It can only turn telemetry off, never on, and it
cannot change where events go. Other values, such as `false` or `1`, have no effect.

## Register a provider

A provider is a conda plugin that implements the `conda_otel_providers` hook.
Register the hooks module in `pyproject.toml`:

```toml
[project.entry-points.conda]
my-provider = "my_provider.hooks"
```

Example `my_provider/hooks.py`:

```python
from conda.common.configuration import PrimitiveParameter
from conda.plugins import hookimpl
from conda.plugins.types import CondaSetting


@hookimpl
def conda_settings():
    yield CondaSetting(
        name="my_provider",
        description="Whether to send conda-otel events to my provider",
        parameter=PrimitiveParameter(True, element_type=bool),
    )


@hookimpl(optionalhook=True)
def conda_otel_providers(context):
    if context.plugins.my_provider:
        from my_provider.exporter import make_exporter

        from conda_otel.core import Provider

        yield Provider(name="my-provider", exporter=make_exporter(context))
```

`Provider` takes these fields:

- `name` identifies the provider in flush results and debug logs.
- `exporter` is the OpenTelemetry `LogRecordExporter` that sends the log records.
- `resource_attributes` (optional) are OpenTelemetry resource attributes for this provider's log records.
- `transform` (optional) takes an `Event` and returns a changed `Event`, or `None` to drop the event for this provider.

The provider is on by default. Users turn it off in `.condarc`:

```yaml
plugins:
  my_provider: false
```

or with the environment variable `CONDA_PLUGINS_MY_PROVIDER=false`.

## License

BSD 3-Clause. See [LICENSE](LICENSE).
