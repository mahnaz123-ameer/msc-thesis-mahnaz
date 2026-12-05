# Complex ChatGPT pytest summary

- Functions in dataset: 93
- Test cases: 492
- Suite results: {'passed': 33, 'skipped': 5}
- Method: up to 20 varied normal/edge/invalid inputs per newly generated complex function; assertions check return type or expected exception

| Function ID | Status | Cases | Passed | Failed | Skipped |
|---|---:|---:|---:|---:|---:|
| fastapi__fastapi._compat.shared__annotation_is_pydantic_v1 | passed | 14 | 14 | 0 | 0 |
| fastapi__fastapi._compat.shared__field_annotation_is_complex | passed | 14 | 14 | 0 | 0 |
| fastapi__fastapi._compat.shared__field_annotation_is_scalar_sequence | passed | 14 | 14 | 0 | 0 |
| fastapi__fastapi._compat.shared__field_annotation_is_sequence | passed | 14 | 14 | 0 | 0 |
| fastapi__fastapi._compat.shared__is_bytes_sequence_annotation | passed | 14 | 14 | 0 | 0 |
| fastapi__fastapi._compat.shared__is_uploadfile_sequence_annotation | passed | 14 | 14 | 0 | 0 |
| fastapi__fastapi.dependencies.utils__request_params_to_args | passed | 20 | 20 | 0 | 0 |
| fastapi__fastapi.encoders__jsonable_encoder | passed | 20 | 20 | 0 | 0 |
| fastapi__fastapi.openapi.utils__get_fields_from_routes | passed | 11 | 11 | 0 | 0 |
| fastapi__fastapi.openapi.utils__get_openapi | passed | 20 | 20 | 0 | 0 |
| fastapi__fastapi.sse__format_sse_event | passed | 20 | 20 | 0 | 0 |
| fastapi__fastapi.utils__deep_dict_update | passed | 20 | 20 | 0 | 0 |
| flask__flask.cli__load_dotenv | passed | 20 | 20 | 0 | 0 |
| flask__flask.helpers__get_root_path | passed | 12 | 12 | 0 | 0 |
| httpx__httpx._config__create_ssl_context | passed | 20 | 20 | 0 | 0 |
| httpx__httpx._content__encode_content | passed | 11 | 11 | 0 | 0 |
| httpx__httpx._main__trace | passed | 20 | 20 | 0 | 0 |
| httpx__httpx._transports.default__map_httpcore_exceptions | passed | 1 | 1 | 0 | 0 |
| httpx__httpx._urlparse__encode_host | passed | 11 | 11 | 0 | 0 |
| httpx__httpx._urlparse__normalize_path | passed | 12 | 12 | 0 | 0 |
| httpx__httpx._urlparse__urlparse | passed | 20 | 20 | 0 | 0 |
| httpx__httpx._urlparse__validate_path | passed | 20 | 20 | 0 | 0 |
| pydantic__pydantic._internal._core_metadata__update_core_metadata | passed | 20 | 20 | 0 | 0 |
| pydantic__pydantic._internal._decorators__mro_for_bases | passed | 11 | 11 | 0 | 0 |
| pydantic__pydantic._internal._decorators__unwrap_wrapped_function | passed | 20 | 20 | 0 | 0 |
| pydantic__pydantic._internal._generics__replace_types | passed | 20 | 20 | 0 | 0 |
| pydantic__pydantic._internal._known_annotated_metadata__collect_known_metadata | passed | 11 | 11 | 0 | 0 |
| pydantic__pydantic._internal._repr__display_as_type | passed | 15 | 15 | 0 | 0 |
| pydantic__pydantic._internal._typing_extra__is_classvar_annotation | passed | 14 | 14 | 0 | 0 |
| pydantic__pydantic.dataclasses__dataclass | skipped | 1 | 0 | 0 | 1 |
| pydantic__pydantic.fields__Field | skipped | 1 | 0 | 0 | 1 |
| pydantic__pydantic.fields__computed_field | skipped | 1 | 0 | 0 | 1 |
| pydantic__pydantic.functional_validators__field_validator | skipped | 1 | 0 | 0 | 1 |
| pydantic__pydantic.json_schema__models_json_schema | passed | 20 | 20 | 0 | 0 |
| pydantic__pydantic.main__create_model | skipped | 1 | 0 | 0 | 1 |
| pydantic__pydantic.networks__validate_email | passed | 12 | 12 | 0 | 0 |
| pydantic__pydantic.plugin._loader__get_plugins | passed | 1 | 1 | 0 | 0 |
| pydantic__pydantic.version__version_info | passed | 1 | 1 | 0 | 0 |
