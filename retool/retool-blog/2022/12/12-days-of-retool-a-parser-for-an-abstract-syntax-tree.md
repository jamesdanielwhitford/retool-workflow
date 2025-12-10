*This blog post was published on December 06, 2022.*

# 12 Days of Retool: A Parser for an Abstract Syntax Tree


To help wind down an exciting year at Retool, your friends on the Developer Experience team ([Christina](https://twitter.com/cszhu), [Amit](https://twitter.com/amit), and [Kevin](https://twitter.com/kevinwhinnery)) will be sharing twelve holiday hacks to explore some parts of JavaScript and the Retool platform you might not have seen before. Every working day from today (December 7th) until December 22nd, check the Retool blog for a new hack to enjoy! A complete list of the posts so far can be found at the bottom of this page.


In today's post, we'll discover what an abstract syntax tree is, what you might use it for, and how you can see it in action by including an external JavaScript library in a Retool application.


## A Parser for an Abstract Syntax Tree


## A Parser for an Abstract Syntax Tree


One the first day of Retool holiday hacks, I'd like to share with you - a parser for an [abstract syntax tree](https://en.wikipedia.org/wiki/Abstract_syntax_tree) (AST).


It's possible that you've never had to directly deal with an AST before, but they are a critical component of the build tools and compilers we use every day. An AST creates an object representation of the syntactical content of a block of text, usually a source code file. An AST can be used to determine the order in which operations are performed in a program, or check it for syntax errors. You might even use an AST to automatically generate source code from dynamic input of some kind.


To play around with an AST and see what data it can give us, we will build an AST parser and visualizer for JavaScript in Retool. [You can see it in action here](https://whinnery.retool.com/embedded/public/7b2ea256-1115-426b-8467-aee28fda8278) - you can also download the [application JSON definition](https://gist.githubusercontent.com/kwhinnery/ec794914484309f8b60530de7d873d6e/raw/c8a7898e0726d2d3c69dfd6583bc5c85c40e58f5/ast-parser.json), and [import it](https://docs.retool.com/docs/import-export-apps#import-apps) into your own Retool instance to play around with it yourself.

An AST Parser, built in Retool

To generate an AST object for a piece of JavaScript code, copy your code into the text box on the left. Click the "Generate AST" button to create a JSON visualization of your code in the container on the right! If you'd like a quick snippet of code to test with, here's the code from the screenshot above - it's part of the [popular JavaScript utility library lodash](https://cdn.jsdelivr.net/npm/lodash@4.17.21/_apply.js).


## How it works


## How it works


To generate the AST object, I used [acorn](https://github.com/acornjs/acorn), a popular open source library built to generate ASTs for JavaScript code. Acorn is available on a [public CDN here](https://cdnjs.com/libraries/acorn/8.7.1). Note that this hack uses version 8.7.1. I tried using the latest version as of this writing (8.8.1), but I encountered errors when using this build (both in and outside of Retool).


In order to use acorn (or any an external JavaScript library from a CDN) in Retool, I needed to [add it to the set of external scripts loaded by my Retool app](https://docs.retool.com/docs/custom-js-code#application-specific-preloaded-javascript). After doing so, the "acorn" object was available globally anywhere I could write JavaScript in Retool. In the [event handler](https://docs.retool.com/docs/event-handlers#event-handler-actions) for the "Generate AST" button, I added a short script to access the contents of the input text field, generate an AST object from that code, and store the resulting object in a [temporary state variable](https://docs.retool.com/docs/temporary-state).


With the AST generated and stored in a temporary state variable, I now just need to display it in a usable form. Luckily, Retool has a [built-in component for visualizing JSON data](https://retool.com/components/json-explorer). In the properties for this component, I use the [double curly brace data binding format](https://docs.retool.com/docs/assemble-components#component-properties) to bind the value for the JSON Explorer to the value of my temporary state variable.

Binding the JSON Explorer component value to a state variable containing an AST object

## Wrapping up our present


## Wrapping up our present


I hope you enjoyed hacking around with abstract syntax trees in Retool! After adding in an external JavaScript library from a CDN, and dragging a few components together, we were able to build a UI to visualize the AST for a piece of JavaScript code. And if you're really into trees... you should check out this awesome piece from Bob Nisco on [how Retool recently built a complex tree UI for the Retool editor](https://retool.com/blog/designing-a-ui-for-tree-data/).


Today's hack is just the beginning of 12 Days of Retool. Check back tomorrow for another holiday demo featuring "[Two Tuple Hacks](https://www.retool.com/blog/12-days-of-retool-two-tuple-hacks)".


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
