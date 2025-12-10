*This blog post was published on May 13, 2022.*

# The 2023 guide to Vue components


*This post was written with help from Ikeh Akinyemi.*


Vue components are usually suffixed with the `.vue` extension. They're custom elements that are created using JavaScript objects, an HTML-like syntax, and sometimes a style block to style the component. Components can receive data from other components, known as props, which can be imported and used by multiple components.


The examples outlined in this post require Vue3.


Here's an example of a typical Vue component:


Vue provides a compiler that processes the content in `<template>` and returns a render function, which in turn returns a virtual DOM node—Vue's DOM, which determines what UI will be updated and rendered in your browser's DOM.


In this guide, you'll learn about different types of components in Vue, how they work, and the use cases for each of them.


## Class components


## Class components


Vue allows you to create a component with class-like syntax using a built-in library called `vue-class-component`. Many devs use `vue-property-decorator`, which you can learn more about [here](https://github.com/kaorun343/vue-property-decorator), because it comes with special features called [decorators](https://www.typescriptlang.org/docs/handbook/decorators.html)—a kind of declaration that can be attached to a class, method, accessor property, or parameter, usually in the form `@expression`. Class-like syntax promotes object-oriented programming (OOP) concepts such as inheritance, where you can inherit certain properties, values, or methods from another class or object using the extends keyword.


A good time to use class components is when you have a complex component, such as a modal or a form. Using class components will help organize your code into separate methods and properties, which improves readability.


## How it works


## How it works


To use the Vue class component, you have to install it:


Here’s a typical sample code snippet for class components in Vue:


The `template` tag is used to specify the HTML-like syntax that maps to the DOM. Its data can be manipulated and set using methods and properties instantiated in the `script` tag. The `@Component` decorator makes your class a Vue component, while the next line defines the name of your component: `Greet`. This component inherits Vue properties and methods—for example, the `mounted()` method—and then exports them so other components can make use of them.


The `Greet` component can then be imported and used as follows:


## Dynamic components


## Dynamic components


Dynamic components allow you to switch between components at run time. Instead of using unique components separately, you can use a dynamic component to render a component based on certain conditions. It can replace conditional directives like `v-if`, `v-else`, and `v-else-if` with the `v-bind:is` directive which can also be written as `:is`, like so:


Dynamic components can make your code much more reusable. They can also enhance speed, as they reduce page loads by rendering components dynamically rather than routing to the individual components.


Some sample use cases for dynamic components are:


- navigating between tab components
- rendering different contents on the page based on a user's login status
- rendering different pop-ups dynamically


## How it works


## How it works


A dynamic component accepts a component by passing in the name of the component as the parameter, or in some cases, as the options object of the component. First, you have to import the components to be used dynamically:


Next, create a variable to represent the current component, which will be rendered by default and then dynamically later on based on user actions. This variable can be created as follows:


And finally, we can add the components to our template:


## Single-file components


## Single-file components


A single-file component (commonly referred to as SFC) comprises of three blocks:


- The `<template></template>` block, which is like the HTML of the UI.
- The `<script></script>` block, where the logic and functionality of the application is processed.
- The `<style></style>` block, which is responsible for styling the UI.


It is solely responsible for its layout/structure, logic, and style. This is what a typical single-file component looks like:


Some of the benefits of using single-file components are that it's constructed using familiar HTML, CSS, and JavaScript syntax, and that it encapsulates all concerns (structure, logic, and style) of an element in one component. It can also receive a scope attribute, such as `<style scoped>`, to its styling tag to restrict styles to a particular component.


Use cases for single-file components include:


- creating single-page applications
- creating static pages


## How it works


## How it works


The `<template>` block allows you to bind the rendered DOM to your specified Vue instance's data (usually in the `<script>` block), which then gets compiled into the virtual DOM. During development, the `<style>` block is injected into the browser as actual `<style>` tags to simplify hot updates.


The single-file component is usually pre-compiled by a [Vue library](https://github.com/vuejs/core/tree/main/packages/compiler-sfc) called `@vue/compiler-sfc` into standard JavaScript and CSS.


## Functional component


## Functional component


Functional components in Vue are components with no state, no lifecycle methods, and no instances, which means you cannot use the `this` keyword in them. Since they don't maintain their own state, they're not reactive. They can take in props and render a UI based on the received props, but they can't know when the data has changed. It's important to note that they are different from a [render function](https://vuejs.org/guide/extras/render-function.html), but can contain render functions in them.


Here's what a functional component template looks like:


Since functional components have no state or reactivity, they're very fast, and because of their relative simplicity, they're easy to write and debug compared to dynamic components.


Use cases for functional components include:


- presentational UIs where state or reactivity is not required
- looping (using the `v-for` directive) and rendering list items


## How it works


## How it works


The functional component works just like the single-file component, only in this case, it has no state or instance, and includes a `functional` keyword in its `<template>` tag, which is what tells Vue that it is a functional component.


## Table component


## Table component


Table components, as the name implies, are components that allow you to render data in tabular form. In Vue, most developers use libraries like [Bootstrap](https://getbootstrap.com/) to render table components. To learn more about this, you can look at the [BootstrapVue documentation](https://bootstrap-vue.org/docs).


Here's what a typical code snippet of a table component looks like:


Table components are useful because they help you clearly structure comparable or statistical data.


Some use cases for table components are:


- rendering statistical data
- illustrating differences between options, such as listing pricing and subscription options for an online product


## How it works


## How it works


Table components usually have a header, which is denoted using `<thead>`, and a table body. The body holds table rows and columns, which are represented using `<tr>` and `<td>` tags. This component can accept props and compute data to manipulate data that it renders. It can work with state, or work as functional components do, and it simply renders nonreactive tabular data.


Helpful? Have feedback? Tell us on [Twitter](https://twitter.com/retool).


And if you are building an internal tool, a personal app, or prototyping something cool, consider Retool's component library. You'll have over 90 components ([example](https://retool.com/blog/new-input-ui-component-library/)) to build polished and performant apps, with countless configuration options.
