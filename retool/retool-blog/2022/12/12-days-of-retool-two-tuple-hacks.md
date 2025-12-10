*This blog post was published on December 07, 2022.*

# 12 Days of Retool: Two Tuple Hacks


Welcome back for day two of **12 Days of Retool**! Yesterday, [we learned about abstract syntax trees](https://retool.com/blog/12-days-of-retool-a-parser-for-an-abstract-syntax-tree/) and how to include external scripts in Retool apps. If you missed that post, or any other one during the 12 Days of Retool, a link for every post can be found at the bottom of this page.


Today, we'll show how and when to use a [tuple](https://en.wikipedia.org/wiki/Tuple) (or at least a tuple-like array) in JavaScript for two specific kinds of data, and share one sample Retool app that includes a notable example of "tuples" in a custom component.


## What is a tuple?


## What is a tuple?


A [tuple](https://en.wikipedia.org/wiki/Tuple) is an ordered list of items, like an array or linked list. In many programming languages ([like Python](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)), a tuple is a primitive data type that can be used to represent sequential data. But unlike many other list data types, tuples are [immutable](https://en.wikipedia.org/wiki/Immutable_object). Making this data immutable can be convenient for a programmer when data consistency or performance optimization are required. In Python, you would declare a tuple using parentheses and comma-separated values.


## Tuples in JavaScript


## Tuples in JavaScript


As of December 2022, JavaScript does not have an actual tuple as a primitive data type, though there is an ongoing [proposal to create both tuples and records](https://github.com/tc39/proposal-record-tuple). For use cases that could benefit from a tuple-like data structure, JavaScript developers must use an array of a documented length with data in a meaningful position semantically.


If JavaScript doesn't have tuples, when is it beneficial to pretend as if they do exist? This technique is handy in two situations:


- When you'd like to pass around data that is naturally related using a single object reference
- When position has actual meaning for the data being handled


In the Python example above, we created a tuple representing an X/Y coordinate pair. Having the X and Y values follow one another in a sequence is a natural way to represent this data, because 2D coordinates are generally given in this format in mathematics. In JavaScript, we can conveniently assign positional data to variables using [array destructuring](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Destructuring_assignment):


In addition to representing data that is naturally sequential, a tuple can also be a useful way of grouping together data that is naturally connected in a single object reference. You might have a function which takes an array of numbers, and returns both the highest and the lowest values from the list. You could return a "tuple" that allows the consumer of the function to easily access both values.


## Tuples in React (and Retool Custom Components)


## Tuples in React (and Retool Custom Components)


A popular usage of tuples that JavaScript developers may be familiar with can be found in [React Hooks](https://reactjs.org/docs/hooks-intro.html), in particular the [state hook](https://reactjs.org/docs/hooks-state.html). The state hook returns a state variable and a function to set that state variable as a pair of values in an array, designed to leverage destructuring in JavaScript code.


If you create a [custom component for a Retool application](https://docs.retool.com/docs/custom-components), chances are good that you'll use this pattern there as well. If you're curious, you can see how a custom React component, using the useState hook, works in the context of a Retool application ([live example](https://whinnery.retool.com/embedded/public/ddca24fb-a181-4b68-9efd-010796d7145f)). You can download the [application JSON here](https://gist.githubusercontent.com/kwhinnery/067a0c717dd49255c117dc74c6f35e60/raw/051c49b46d0841e4a1f86508cf7d4bd07beb2383/tuple-hacks.json), which you can then [import into your own Retool instance](https://docs.retool.com/docs/import-export-apps#import-apps).

Two examples of state management in a Retool custom component

The example on the left uses the useState hook, and returns the state management tuple interface that we just saw. Here's the code driving the custom component on the left:


For the sake of completeness, I also added a second example on the right that shows how you'd typically manage state in a Retool app with a custom component. Rather than using the state hook to manage state locally within the context of the iframe that houses a custom component, you would use the "model" state configured in the Retool application UI.

Using state managed by the wrapping Retool application

This component code doesn't contain a tuple, but instead uses the "model" object and "modelUpdate" function to manage state that is shared across the component and the parent Retool application. Here is the code driving the custom component on the right:


## Tuple to tango


## Tuple to tango


Today, we learned about the tuple as a data structure, and how to approximate it in JavaScript. We also learned when a tuple might be useful, and shared a few practical examples in React (in the context of a Retool custom component).


I hope you enjoyed today's hack! Below, you'll find a list of every post from the **12 Days of Retool**. Make sure to swing by tomorrow when we tackle type coercion with "Three Equal Signs".


## All 12 Days of Retool posts


## All 12 Days of Retool posts


- [Day 1: A parser for an abstract syntax tree](https://retool.com/blog/12-days-of-retool-a-parser-for-an-abstract-syntax-tree/)
- [Day 2: Two tuple hacks](https://www.retool.com/blog/12-days-of-retool-two-tuple-hacks)
- [Day 3: Three equal signs](https://www.retool.com/blog/12-days-of-retool-three-equal-signs/)
- [Day 4: Four CRUD operations](https://retool.com/blog/12-days-of-retool-four-crud-operations/)
- [Day 5: Five Sidebar Wins](https://www.retool.com/blog/12-days-of-retool-five-sidebar-wins/)
- [Day 6: Six Commands in a Palette](https://www.retool.com/blog/12-days-of-retool-six-commands-in-a-palette)
- [Day 7: Seven Big Fish Swimming](https://www.retool.com/blog/12-days-of-retool-seven-big-fish-swimming)
- [Day 8: Eight Bits of Gaming](https://www.retool.com/blog/12-days-of-retool-eight-bits-of-gaming)
- [Day 9: Nine Star Wars Movies](https://www.retool.com/blog/12-days-of-retool-nine-star-wars-movies)
- [Day 10: Ten Retool Videos](https://www.retool.com/blog/12-days-of-retool-ten-retool-videos/)
- [Day 11: Eleven Best FIFA World Cup Games](https://retool.com/blog/12-days-of-retool-eleven-best-football-world-cup-games/)
- [Day 12: Twelve Lines of AI Poetry](https://www.retool.com/blog/using-the-chatgpt-and-dall-e-api-to-write-ai-poetry)
