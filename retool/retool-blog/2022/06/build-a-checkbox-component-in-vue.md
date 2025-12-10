*This blog post was published on June 06, 2022.*

# Building a checkbox component in Vue


In this tutorial, we'll look at how to create checkbox and checkbox group components in Vue.js.


In Vue, UI components can be developed using the [Options API](https://vuejs.org/api/options-state.html#data) or the newer [Composition API](https://vuejs.org/api/composition-api-setup.html).


The [Options API](https://vuejs.org/api/options-state.html#data) uses options such as data, methods, and computed to define the UI component. The [Composition API](https://vuejs.org/api/composition-api-setup.html), on the other hand, comes with a [set of APIs](https://vuejs.org/api/composition-api-setup.html#basic-usage) that allow us to build components using imported functions instead of declaring options. In this tutorial, we'll be using the Composition API.


We'll also use the SFC ([Single File Components](https://vuejs.org/guide/scaling-up/sfc.html)) approach for component development.


An SFC file has three parts: the script, the template, and the style. The **script **section is where all the JavaScript code goes. The HTML code will be put in the **template **section. In the **style **section, the styles for the HTML will be written.


Here is the typical structure of an SFC file:


As you can see, all of the UI code is contained in one place. This eliminates the need to switch between files frequently while developing UI components.


## Checkbox


## Checkbox


Let’s get started by creating a **checkbox.vue** file and defining some props under the script section.



We've set up five properties:


- **value **- value of the checkbox
- **label **- label for the checkbox
- **checked-**boolean checked state of the checkbox
- **id-**unique id of the checkbox. We’ll generate unique IDs with the [nanoid ](https://github.com/ai/nanoid)library.
- **disabled-**boolean disabled state of the checkbox


[defineProps ](https://vuejs.org/api/sfc-script-setup.html#defineprops-defineemits)returns a props object, which can be used to access all of the props in the SFC file's script and template sections.


Next, we define emits using [defineEmits](https://vuejs.org/api/sfc-script-setup.html#defineprops-defineemits). Emits are used to define custom events in Vue. A parent or host will usually listen to the event and take in the data that the child provides. In our case, the **checkbox group** is the parent component that will listen to this event.


The next step is to create two [computed properties](https://vuejs.org/guide/essentials/computed.html). Most of the time, computed properties are used to calculate values when any reactive dependencies change.In our case, the computed properties will monitor the **checked** props and generate class names accordingly.


The first computed property (**wrapperClass**) is applied to the checkbox wrapper element.



When the checked state is true, the string "**check-box–checked**" is included in the wrapperClass property.


Before we set up the next computed property, let's quickly see how to use SVG icons, as we'll need two different icons to represent the checked and unchecked states. If you're developing with [vite](https://vitejs.dev/), you can use the [vite-svg-loader](https://www.npmjs.com/package/vite-svg-loader) library to use SVG files directly in your project.


Here are some [examples](https://github.com/jpkleemans/vite-svg-loader/tree/main/examples) of how to use vite-svg-loader to load SVG files in vue.

After setting up the icon configuration, let's write a computed property that uses the checked prop to show the checked or unchecked icon.


Now that we have the computed properties ready, it's time to set up an event handler for the click event.


When the checkbox is clicked, the handler emits the onChange event that we denied earlier via the definEmits and passes the checkbox's id.


In a short while, we will see how to capture this event in the parent component and execute some action based on the **id** passed. But first, some HTML.


## HTML


## HTML


Now that we've set up the properties and event handlers, let's go ahead and create some basic HTML.


In an SFC file, all HTML code should be wrapped in a template tag. Let's take a closer look at how the parent div will look.


We've defined a number of attributes for the div, so let's look at what each one means.


**class:** Class names are attached to HTML elements using the class attribute (note, unlike className in React). The ":" in front of the class indicates that the value of the class will be bound to a property defined in the script section. In our case, the class is bound to the computed property **wrapperClass **that we created earlier.


**tabindex:** tabindex is an HTML property that allows you to focus on an HTML element using the keyboard.


**role:** The role attribute is used to describe the type of HTML element. This is mostly used by screen readers, and in our case, we set the value to checkbox.


**aria-checked: **The ARIA attribute aria-checked describes the current state of the checkbox.(ARIA attributes are HTML attributes that make the user interface more accessible, particularly for screen reader users.) The value has been bound to the checked prop in this case. Every time the state of the checkbox changes, the value of this attribute changes to true or false.


Let's take a look at the div's contents. Within the div, we will show two elements.


- An **Icon** to signify the state of the checkbox
- A **Label** for the checkbox


Let’s run through them.


## Icon


## Icon


Here, the span element's class property is bound to the iconClass computed property we defined earlier.


As previously stated, we'll use two SVG icons to represent the checked and unchecked states.


- **Square Icon:** Unchecked state
- **Checked Square:** Checked state


The tutorial makes use of SVG icons from the [Feathers icon set](https://feathericons.com/). You can choose icons from the same library or from your favorite icon set.


[v-if](https://v2.vuejs.org/v2/guide/conditional.html?redirect=true) is a Vue.js directive that conditionally renders an HTML element based on a value or prop. When the checkedpropis true, we display the CheckedSquare icon, and when it is false, we show the Square icon.


## Label


## Label


We use a span to display the label. The id for the span is generated on the fly using the id prop. This ID is important since it will be how the parent group component knows which boxes are checked.


This is how the entire template should look.


## Styles


## Styles


Finally, let's add some style to the checkbox to make it look nicer.


Styles are scoped locally, and you don’t have to worry about class names colliding.


We can quickly test the checkbox component that we created with the following code.


If all goes well, you should have the checkbox rendered.



## Checkbox group


## Checkbox group


Beyond using a single checkbox in your form, you may want to present your users with a list of options and allow them to select a subset of those options. It's called a checkbox group in UI/UX terms, and that's what we'll build next.


Let's start by defining the[ properties, emits, and refs](https://vuejs.org/api/sfc-script-setup.html#defineprops-defineemits) for the checkbox group.


## Properties


## Properties


We will define a single prop called “**items**” of type Array. The **items **prop represents a collection of checkboxes. Each item contains the id, name, value, and checked state of the checkbox.



## Emits


## Emits


Next, we need to use defineEmits to set up the onChange event. This will be used to send out a change event whenever one of the checkboxes changes its state.


## Refs


## Refs


Refs are reactive data sources. Whenever the ref data is updated, the view bound to the ref is automatically re-rendered to reflect the new data state.


The checkbox collection passed via the **items** prop is transformed and stored in itemsRef.


While storing the array in its initial state, we also include a unique id for every item with the help of nanoid.


## Event handler


## Event handler


The checkbox group should process the change events originating from each checkbox and update the state accordingly. For this purpose, we need an event handler.


The event handler takes an id as a parameter and toggles the checkbox's state.


The next line from the above snippet takes the data from the checkboxes and turns it into a new array with the checked state turned on for the item with the matching id.


The reactive data source is then updated with the following snippet.


Finally, we emit the onChange event with the updated array.


## HTML


## HTML


Next, we need to create the HTML for the checkbox group.


In the above code, the outer div serves as a wrapper for all the checkboxes.


The [v-for](https://v2.vuejs.org/v2/guide/list.html) directive is a Vue.js directive that is used to render collections. In our case, we're rendering a list of checkboxes. Along with that, we also need to pass down the properties of each checkbox item.


The following lines pass the properties down to the checkbox component.


The properties of the checkbox component are id, label, value, and checked. The additional [key property](https://vuejs.org/api/built-in-special-attributes.html) is important for rendering lists efficiently, and the value for it should be unique. For this reason, **“id”** is passed as the value for **:key**.


The main purpose of the key property is to help Vue's virtual DOM algorithm find vnodes when comparing the new list of nodes to the old list. Vue uses these keys to figure out which HTML elements it needs to remove, update, or add to the list.


Finally, we wire up the handleOnChange with the following code.



Whenever a change event is emitted by any of the checkbox components, the **handleOnChange **method gets invoked and sets the state of the checkboxes appropriately.


Now that we have both the checkbox and checkbox-group ready, let's see how the finished code for both the checkbox and checkbox-group looks.



**checkbox.vue**


**checkbox-group.vue**


## Checkbox group in action


## Checkbox group in action


Now that we've created the checkbox group, let's put it to use.



In this code, we have imported the checkbox group within the script tag and used it under the template section like any other HTML tag. An array of options is passed to the component via the items prop.


If all goes well, then you should see the checkbox group rendered.


For reference and learning, the entire Vue project is available on [codesandbox](https://codesandbox.io/s/vue-checkbox-forked-g37v15?file=%2Fsrc%2Fcomponents%2Fcheck-box.vue).


## To sum it up...


## To sum it up...


In this tutorial, we used Vue's new composition API to build a checkbox and a checkbox group. Along the way, we learned how to use the brand-new API to expose props and emit events, as well as how to structure vue components using the SFC concept.


Questions? Comments? [Tweet us](https://twitter.com/retool).

