*This blog post was published on November 13, 2023.*

# How to build a React switch


Sometimes, you just need to switch things up.


Say, from “on” to “off.” “Light mode” to “dark mode.” “Available” to “unavailable.”


The ever-toggleable React switch component is just the ticket to make that possible. And with [React’s component-based architecture](https://retool.com/blog/react-component-libraries), it’s common for developers to build a React switch component that they can import across an application.


Let’s explore how to build a React switch from scratch, the basic component structure, and how to customize a switch component with consideration toward ease of use.


## First things first, what is a React switch component?


## First things first, what is a React switch component?


A switch is a common UI component that displays and toggles a state between two possible values. It typically represents a boolean, like “True or False” and “Yes or No”. Additionally, [under WAI-ARIA guidelines](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Roles/checkbox_role), there’s a third mixed state reflecting a partially checked checkbox. (Today’s example won’t cover that, but we encourage you to center accessibility and get familiar with those guidelines!)


Also, to be super clear, the switch component we’re working with today is not a JavaScript switch statement—which is a totally different native logic statement.


## Why should you use a React switch component?


## Why should you use a React switch component?


Building a React switch component makes it easy for a user to handle booleans. With a simple import statement, developers could drop-in a component that has all the bells and whistles to handle toggle events.


## Designing the component


## Designing the component


There are certain design considerations to keep in mind when building a robust React switch component. Ideally, the component needs to match your app or company’s design language without overcomplicating the switch’s logic or functionality.


## Defining the basic component structure


## Defining the basic component structure


The most simple React switch component needs two core input props:


- A `value` variable that defines the switch’s state. This variable could be a number (e.g., `0` and `1`) or string (e.g., `“on”` and `“off”`). However, it’s cleanest to use the native boolean type (e.g., `true` and `false`).
- A `onChange` function that can be invoked to mutate the switch’s value. It’s important that this be a prop given React’s unidirectional data flow—the `value` shouldn’t ever be modified directly.


Additionally, a React switch requires a very basic HTML structure. Foremost, it needs a main container div whose background represents the switch’s state. It also needs a togglable switch element—a “handle” or “knob”—that moves upon click.


Technically, this can be accomplished with just a single div element in addition to its `::before` or `::after` properties being repurposed for the handle, but given that React is an abstraction layer that simplifies re-using code, such over-the-top conciseness isn’t generally necessary.


## Supporting a color theme


## Supporting a color theme


In this example, we’ll use four color states—the color of the switch’s background and the switch’s handle as well as the same when the switch is enabled.


Some switches might bake these colors into the component if the switch is to appear the same throughout the application. But accepting additional props to alter these colors can be a nice optional feature, especially if the switch is used in alternative contexts (e.g., a negative context when the switch is disabling a feature).


## Setting valid colors for the toggle switches


## Setting valid colors for the toggle switches


It’s important that the toggle switch communicates to the user when it is on versus off. In some cases, we might want to make these colors props so that the component can switch colors in various settings. (For instance, a switch disabling something might be **red** when **on.**)


Thankfully, React makes such customization easy. We just have to include two additional props—an `checkedColor` prop and an `uncheckedColor` prop where the valid colors are ingested into the component. Another set of two props—checkedHandleColor and uncheckedHandleColor—are fantastic for altering the handle or knob’s color theme.


## Considering user interactions with the React switch


## Considering user interactions with the React switch


There are various user interactions to consider when building a React switch component. These include handling toggle events. Three common props are onToggle, onTrue, and onFalse to fire during the respective events.


These props enable the React switch to trigger logic whenever a user interacts with it.


## Including a hidden native checkbox input


## Including a hidden native checkbox input


Finally, it’s important that the React switch contains a native input checkbox element that’s hidden with the correct data binding to the component’s props. This helps keep the underlying form accessible by using native form fields that are cleanly defined to the DOM. It’s quite easy to do this with a checkbox’s native props.


## Coding the component


## Coding the component


We’ll progressively build out the component, slowly adding more robust functionality to address the previous concerns.


## Starting with a base component


## Starting with a base component


Given a React switch component’s functionality is rather simple, we’ll start out with a simple functional component. To begin, we’ll populate it with a container div and an empty div that’ll become our handle.


## Adding functionality to change state


## Adding functionality to change state


We’ll add an `onClick` function to the container div that’ll change the switch’s state on user interaction.


## Additional conditional styling to reflect state


## Additional conditional styling to reflect state


We’ll now add some conditional CSS styling to reflect state. This could be done using defined CSS classes, but to stick with just JavaScript, we’ll use the native style prop. Here’s where you can really get creative with your switch’s look and feel. For my design, I’ll be utilizing the following techniques:


- An absolutely positioned knob that’s always 3px from the border on either state. Here, using an absolutely positioned div is clean because the switch is a fixed size.
- Conditionally set `backgroundColor`


My design might have code that looks like this:


There are near-infinite ways to style your switch, so do whatever best fits your application! (And if you use any React CSS libraries like styled-components, be sure to leverage those for consistency across your application.)


## Adding animation to your switch


## Adding animation to your switch


We can use the native CSS `transition` property to add animation to our switch. We simply add a transition property to each element in our component—both the container and the handle:


This gives the switch a natural one-second transition. Additionally, to meet a more thorough accessibility standard, [you can disable transitions](https://www.a11ymatters.com/pattern/checkbox/#:~:text=block%3B%0A%7D-,Reducing%20Animations,-Some%20users%20don%E2%80%99t) if a browser or OS-based “reduce motion” setting is ticked. (Separately, if you’re interested in learning more about animation in React, I cover that in this [blog post on React animation libraries](https://retool.com/blog/the-top-animation-libraries-for-react-in-2023).)


## Adding a hidden input box


## Adding a hidden input box


Next, let’s add a hidden input box that’ll act as a DOM-recognized form element that also reflects a switch’s state. This helps with the switch’s accessibility.


Using the native onChange function, we can easily toggle the switch’s value should the input box be altered with something like a screen reader.


## Finally, add additional props for custom colors


## Finally, add additional props for custom colors


If you want to alter the switch’s colors, we could also add some conditional declare statements to define these. We’ll scope these out into intra-class variables to avoid cluttering our style inputs that can also be set as props. Altogether, the component is defined as:


And just like that, we have a fully functional and customizable React switch component!


## Closing thoughts


## Closing thoughts


In this tutorial, we demonstrated how we could create a simple but personalizable React switch component to enable users to toggle boolean functions. The component built here ships with default colors, but those can be customized however you like. Additionally, the React switch is great for accessibility with its embedded native DOM element within the JSX.


*Want to skip the lift? The best React component library is in Retool. We’ve got a React switch component ready to go—give it a try.*
