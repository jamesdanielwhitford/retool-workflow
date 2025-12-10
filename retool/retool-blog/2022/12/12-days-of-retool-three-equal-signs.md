*This blog post was published on December 08, 2022.*

# 12 Days of Retool: Three Equal Signs


Welcome back for day 3 of the **12 Days of Retool!** Yesterday, we learned how we can [approximate tuples in JavaScript](https://retool.com/blog/12-days-of-retool-two-tuple-hacks/) and when they might be useful. If you missed that post, or any others during the 12 Days of Retool, you can find a link to every entry in the series at the bottom of this page.


Today, we are going to examine one of the most famous oddities in the JavaScript programming language - [the strict equality operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality). Along the way, we'll also build a little Retool app to play with different comparison types, and introduce the concept of a [JavaScript transformer](https://docs.retool.com/docs/transformers) to render more complex computed values.


## Compare, dang it!


## Compare, dang it!


In the JavaScript programming language, there are two operators that can be used to check if values are equivalent to one another in [boolean logic](https://en.wikipedia.org/wiki/Boolean_algebra) - the [equality operator ("==")](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Equality) and the [strict equality operator ("===")](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality). When I learned JavaScript [redacted] years ago, these were introduced to me as the "compare" and "compare, dang it!" operators. The primary functional difference between the two is that the strict equality operator does not attempt to do [type coercion](https://developer.mozilla.org/en-US/docs/Glossary/Type_coercion) first before comparing two values. When you use the regular comparison operator, the JavaScript interpreter will try and convert the two values being compared to the same [data type](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures) prior to performing the check.


This particular language feature is the source of [much consternation](https://github.com/denysdovhan/wtfjs) among JavaScript fans and detractors alike. The concept of ["truthiness" and "falsiness"](https://developer.mozilla.org/en-US/docs/Glossary/Truthy#:~:text=In%20JavaScript%2C%20a%20truthy%20value,type%20coercion%20in%20Boolean%20contexts.) in JavaScript is a common stumbling block for newcomers, and the root cause of countless client-side JavaScript errors. While there are [specific cases](https://stackoverflow.com/questions/359494/which-equals-operator-vs-should-be-used-in-javascript-comparisons) where the "==" operator provides the behavior you might prefer, you are usually best served by sticking to the strict equality operator.


## A Retool app to play with comparison, featuring JavaScript transformers


## A Retool app to play with comparison, featuring JavaScript transformers


To play with the behavior of the two comparison operators in JavaScript, I created a simple application in Retool that allows you to enter any two values that can be [JSON parsed](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse), and see what the result of comparing them would be using either the "==" operator or the "===" operator. You can check out the [live app here](https://whinnery.retool.com/embedded/public/37773539-edad-47d1-b18c-f948b4720ff3), and [download the app JSON here](https://gist.githubusercontent.com/kwhinnery/50c267ca58634dc2c80979500b34ce27/raw/4344662ac7017825bda4abc50c46858b4a7d5115/three-equal-signs.json) if you'd like to [import it](https://docs.retool.com/docs/import-export-apps#import-apps) into your own Retool instance.

A JavaScript equality operator test harness, built in Retool

This example application uses [change event handlers](https://docs.retool.com/docs/event-handlers) on each text field to attempt to parse JavaScript objects from the values of each field using [JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse). To display the evaluation statements on the right, I used [JavaScript transformers](https://docs.retool.com/docs/transformers) to create a more complex string of [markdown text](https://www.markdownguide.org/getting-started/) to insert into the UI.


Transformers in Retool can take the place of [computed properties in frameworks like Vue](https://vuejs.org/guide/essentials/computed.html). They provide a convenient way to produce a complex value based on the current state of the application. You can then reference that computed value within the UI without having to write complex logic inline in, say, a [Text component](https://retool.com/components/text). The markdown for the Text component that renders the comparison text in the UI looks like this:


It references the result of two transformers in my application, which produce a more complex string of markdown text based on the values currently in the text fields, and the result of comparing those two values. Here is the code for my transformer which outputs the results of the strict equality comparison.


Note that on lines 1 and 2 above, I am using Retool's [double curly brace data binding](https://docs.retool.com/docs/transformers#include-a-variable-from-your-app) to insert the current values of [temporary state variables](https://docs.retool.com/docs/temporary-state) into the transformer.


## "JavaScript" strict equals "fun"


## "JavaScript" strict equals "fun"


I hope you enjoyed today's quick look at comparing values in JavaScript, and picked up a trick or two from this Retool sample app. Enjoy your weekend, and make sure to swing by the Retool blog again on Monday for our next post in the 12 Days of Retool series, covering "Four CRUD Operations".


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
