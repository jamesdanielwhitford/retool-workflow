# Components

Learn more about Retool's UI components.

Retool's components are functionally similar to React components. They are designed to be modular and reusable, and have internal state. Each component is represented by a JavaScript object that contains all of its properties and their current values. The following is an example of a Text Input component:

```
{  "pluginType": "TextInputWidget2",  "spellCheck": false,  "readOnly": false,  "iconAfter": "",  "showCharacterCount": false,  "autoComplete": false,  "maxLength": null,  "hidden": false,  "customValidation": "",  "patternType": "",  "hideValidationMessage": false,  "textBefore": "",  "value": "Jenny Rosen",  "_validate": false,  "required": false,  "disabled": false,  "minLength": null,  "pattern": "",  "validationMessage": "",  "textAfter": "",  "showInEditor": false,  "showClear": false,  "tooltipText": "",  "labelAlign": "left",  "id": "textInput1",  "formDataKey": "textInput1",  "labelCaption": "Enter your username",  "labelWidth": 33,  "autoFill": "",  "placeholder": "Enter value",  "label": "Username",  "labelWidthUnit": "%",  "invalid": false,  "iconBefore": "",  "inputTooltip": "",  "autoCapitalize": "none",  "loading": false,  "labelPosition": "left",  "labelWrap": false,  "maintainSpaceWhenHidden": false}
```

Similar components often share characteristics, allowing you to switch a component from one to another with little to no change. This makes it possible to switch components as your needs grow without having to rebuild your UI from scratch.

![Switch component](https://docs.retool.comhttps://docs.retool.com/assets/images/e2b6fba5-8f4c-4df7-94f1-4304ce711dec-6ca7514b282ff9ca513efb9dee98d7de.jpg)

## Configuration and properties

You can [write JavaScript](/queries/quickstart) almost anywhere in Retool using `{{ }}` and component property values are available globally. This makes it possible to reference other properties when configuring a value.

For example, you can configure a [Text](https://retool.com/components/text) component to display the value of a [Text Input](https://retool.com/components/text-input) component with `{{ textInput1.value }}` in the App IDE. This also makes it possible to control behavior through truthy or falsy values. You can use expressions like a [ternary operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_Operator) to use different values based on a condition, such as the value of a [Checkbox](https://retool.com/components/checkbox) component.

[Demo](https://docsdemos.retool.com/embedded/public/bbcc55ee-0d8a-46d4-a88a-5b4d8d8bd771%5C)

## Style options

Components inherit style options from either a parent component (if nested) or the current app theme. You can override style options directly as needed.

You can customize the style of each component, or the [Header and Main frames](/apps/concepts/ide#canvas) in the canvas. Select the component or frame to customize, then use the **Appearance** section in the **Inspect** tab of the right panel. There are different style options, such as color or border radius, depending on the type of component or the frame.

![Change table background color](https://docs.retool.comhttps://docs.retool.com/assets/images/ba7b97d19ff19f0912634b7168f0ce81-1800-a546328132ed92e1f2a82f99f2b95b13.jpg)

Color is one of the most effective ways to communicate status or severity to your users. You can set custom color options using the color picker or entering a valid [CSS color value](https://developer.mozilla.org/en-US/docs/Web/CSS/color). You can also select a color from one of the current theme's default colors.

As with other settings, you can [write JavaScript](/queries/quickstart) to conditionally set style options. For example, you can customize the background color of a [Table](https://retool.com/components/table) component column based on whether its quantity is less than or greater than `1000` using `{{ currentSourceRow.quantity > 1000 ? '9ed692' : 'd68b7c' }}`.

![Conditionally set styles based on data](https://docs.retool.comhttps://docs.retool.com/assets/images/de12a012a36aadd6187602346e9e1107-1800-93c287f81e70e7e2197cd5395fa02612.jpg)

## Events

Many components trigger events based on certain user interactions, such as clicking a button or selecting a value. [Event handling](/apps/guides/interaction-navigation/event-handlers) enables you to trigger queries or perform actions based on the type of event.

Retool's approach with components makes it possible for you to build complex UIs that reflect changes immediately and dynamically adjust based on any conditions you need.

![Configure an event handler for a Button](https://docs.retool.comhttps://docs.retool.com/assets/images/0c23bc1a9009268605a8a095e62e9301-1800-6cb8a9b177774c56f1a7ac7ff57e5c0b.jpg)

## Methods

The majority of components include JavaScript _methods_ that control their behavior. Component methods make it possible to write complex JavaScript statements to interact with components and change their state in ways that cannot be achieved with references or inline JavaScript using `{{ }}`.

Similar components often share the same methods. For example, `setValue()` is commonly supported by most inputs as a method to set the value of the component.

```
textInput1.setValue("Hello World");
```

## Presets

A _preset_ is a preconfigured version of an existing component. Retool's component library includes a number of presets for commonly used configurations. For instance, the URL component is a [Text Input](https://retool.com/components/text-input) component that is preconfigured with URL pattern matching and prefix text. The URL component has the same internal state as Text Input, but configured for URL inputs.

## Custom components

If you have a use case that isn't handled by Retool's built-in components, you can build your own [custom component libraries](/apps/guides/custom/custom-component-libraries/) using React and Typescript. Custom components are complex but enable you to develop a component that meets your exact needs.

## Bulk editing

You can select multiple components and edit them at the same time using the Inspector. Select multiple components by clicking and dragging a selection box around them, or by using / + click.

You can bulk edit components of the same type and components of different types. The Inspector shows only settings supported by all of the selected components. Properties that differ between components are identified as `Mixed` in the Inspector.

Not all properties are available for bulk editing. For example, **Content** settings for Tables and Charts cannot be bulk edited.