# Validate inputs and forms

Learn how to validate forms and input components.

Many input components support validation rules. These rules enforce certain requirements on user inputs, such as minimum or maximum length. Configure validation settings in the **Interaction** section of the Inspector.

The validation rules available depend on the type of component you're using. The following lists include common rules:

### Number Inputs

Validation rules common across [number input](/apps/guides/forms-inputs/number-inputs) components:

| Rule | Description |
| --- | --- |
| Allow null | Whether to allow a null value. If true, the input's cleared state is `null` instead of `0`. |
| Minimum | The minimum value to accept. |
| Maximum | The maximum value to accept. |
| Required | Indicates that a value must be provided for this input. |

### Text Inputs

Validation rules common across text input components:

| Rule | Description |
| --- | --- |
| Pattern | A limitation on the type of string to accept. Options are **Email**, **Regex**, or **URL**. |
| Min length | The minimum number of characters to accept. |
| Max length | The maximum number of characters to accept. |
| Required | Indicates that a value must be provided for this input. |

### File Inputs

Validation rules common across [file input](/apps/guides/forms-inputs/file-inputs) components:

| Rule | Description |
| --- | --- |
| Min files | The minimum number of files that can be uploaded. |
| Max files | The maximum number of files that can be uploaded. |
| Min size | The minimum size of uploaded files with optional file size units. Without units, measured in bytes. |
| Max size | The maximum size of uploaded files with optional file size units. Without units, measured in bytes. |
| Required | Indicates that a value must be provided for this component. |

### Date and Time Inputs

Validation rules common across [date and time input](/apps/guides/forms-inputs/dates) components:

| Rule | Description |
| --- | --- |
| Min date or time | The minimum allowed date or time. |
| Max date or time | The maximum allowed date or time. |
| Required | Indicates that a value must be provided for this input. |

### Special Inputs

Validation rules common across special input components:

| Rule | Description |
| --- | --- |
| Required | Indicates that a value must be provided for this input. |

These lists are not comprehensive. Check the **Validation rules** of your component for the full list.

## Apply custom validation rules

You can also create a **Custom rule**. Custom rules support any JavaScript expression that evaluates to a truthy value.

Optionally, set this field to evaluate to a string, which the component displays as an error message.

For example, you could create a custom rule with the following value: `{{ new Date().getDay() === 1 ? 'This input is invalid on Mondays' : '' }}`. This rule triggers an error message to display on Mondays. No error message is displayed on all other days.

![Custom rule](https://docs.retool.comhttps://docs.retool.comdata:image/png;base64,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)

## Validate form submissions

[Forms](/apps/guides/forms-inputs/form) can check the validation status of inputs—enable **Validate inputs on submit** in the **Interaction** section of the Inspector. Each input component supports several validation options. Validation for a selected input is configured in the **Validation** section of the Inspector.

If any single input fails validation, the form fails validation.

For [JSON Schema Form](/apps/guides/forms-inputs/json-schema-form) components, you define [validation rules](https://rjsf-team.github.io/react-jsonschema-form/docs/usage/validation/) in the JSON schema. You can also enable automatic validation by enabling **Live validation** in the Inspector.

You can also modify input properties of JSON Schema Form components by updating the [type](https://rjsf-team.github.io/react-jsonschema-form/docs/usage/single#field-types) field. This can be useful if fields need to accept null values or you need to modify your form to more closely match your data.