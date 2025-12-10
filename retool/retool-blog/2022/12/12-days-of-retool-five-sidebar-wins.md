*This blog post was published on December 13, 2022.*

# 12 Days of Retool: Five Sidebar Wins


Welcome to day five of the 12 Days of Retool! Yesterday, we looked at [Four CRUD Operations](https://retool.com/blog/12-days-of-retool-four-crud-operations/), and how they usually map to HTTP verbs. If you missed that post, or any other post during the 12 Days of Retool, a full list of every post in the series can be found at the bottom of this page. Today, we are going to see five ways that you can use the [newly released Sidebar frame](https://retool.com/blog/introducing-the-sidebar-frame-create-intuitive-interfaces-for-complex-apps/) in Retool to achieve different effects in your Retool apps.


The Sidebar frame provides a key missing piece of the layout puzzle in Retool applications. In many internal apps or apps with multiple screens and pages of content, a sidebar layout helps to manage the complexity by laying our information vertically, in a way that's easier to parse. Here are five examples of how you can use the Sidebar frame in your Retool apps.


## Left navigation for multi-screen apps


## Left navigation for multi-screen apps


A common use case for the Sidebar will be displaying complex and nested navigation structures for a Retool application.

An example left navigation layout using the Sidebar frame

When developing complex Retool apps with multiple pages, it is considered a best practice to break up your larger application into multiple smaller Retool apps, possibly grouped in a folder in the Retool UI. Building your applications this way has two primary advantages:


- **Better performance:** the less data binding expressions, queries, and overall components that are contained with a Retool app, the better that page will perform at runtime.
- **Easier to reason about for developers:** it will be easier for developers and maintainers to figure out what's going on in an application if it is broken down into smaller pieces with fewer moving parts.


To achieve this architecture in Retool, you can approach building your application as a collection of small apps, tied together through a [Navigation component](https://docs.retool.com/docs/navigation). At a high level, your approach to building apps this way would be:


- Create multiple small applications that implement the features of your overall functional offering, with an empty Sidebar frame
- Create a [Module](https://docs.retool.com/docs/modules) which defines the left navigation across all your smaller apps using the [Navigation component](https://docs.retool.com/docs/navigation)
- Add your navigation module to the Sidebar frame for all your smaller apps


This approach works great for the Sidebar, but also works well for shared UI elements in the [Header frame](https://docs.retool.com/docs/app-editor#:~:text=The%20Header%20frame%20allows%20you,always%20visible%20in%20creator%20mode.).


## Searching and filtering


## Searching and filtering


The Sidebar also works great as a collapsible container for search and filter options, or other UI components that don't need to be constantly visible.

A collapsible search and filter UI

Placing filter UI components in the Sidebar frees up more screen real estate for data. And because the Sidebar frame can be [shown or hidden via JavaScript](https://docs.retool.com/docs/app-editor#sidebar-frame), you can create even more space for the main UI frame if needed.


## Scrolling & tab navigation


## Scrolling & tab navigation


The Sidebar also enables two forms of useful in-page navigation - tabs and scrolling navigation.

Tab navigation, embedded in the Sidebar frame

For pages that have a lot of content, the Sidebar can be used to show a tabbed UI that toggles visibility of [multiple views in a Container](https://retool.com/components/tabbed-container). Similarly, you can use the Navigation component to control the scroll position of the page [using the "Scroll Into View" action](https://community.retool.com/t/missing-option-onclick-controlcomponent-to-go-to-a-component-and-bring-it-into-view/12284/4).


## Bookmarks and user preferences


## Bookmarks and user preferences


Finally, the left sidebar makes a great home for bookmarks and other user-generated preferences. In more complex console UIs (like the Google Cloud console or AWS console), the left navigation components often allow users to pin or otherwise bookmark their most commonly used navigation destinations.


Here's a simple Retool application that demonstrates this technique. You can [play around with the app directly here](https://whinnery.retool.com/embedded/public/d2b25380-5e0f-4cc3-9a42-cfd81b45bf2a). You can also [import the app](https://docs.retool.com/docs/import-export-apps) into your own Retool instance using the [JSON app definition here](https://gist.githubusercontent.com/kwhinnery/b76b5309d3cbaacf328f81b7bace7a11/raw/674778136c351986c13a701aced55e9678d1d961/sidebar.json).

A Bookmark UI that uses the Sidebar frame

In this sample, I use the header portion of the Sidebar frame to host a small UI for adding and displaying bookmarks. The body of the Sidebar contains a [Navigation component](https://docs.retool.com/docs/navigation) which maps to each individual tab of the [Tabbed Container](https://retool.com/components/tabbed-container) in the Main content frame. When a user is viewing a different tab in the container, they can click a button in the top left to store a bookmark to this tab in a shorter list.


In this example, we use [local storage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) to keep a list of bookmarked tabs chosen by the user. Our button executes a tiny bit of JavaScript to store the bookmark for us - it gets the key for the currently selected tab, and stores it in a JavaScript object.


Note that accessing local storage in Retool is slightly different than the built-in browser API. To read values, we interact with the `localStorage.values` object rather than `localStorage.getItem()`.


To display the bookmark list, we take advantage of the new "mapped mode" in the Navigation component, which allows us to create a dynamic list of nav items.

Using mapped mode to create a dynamic Navigation component list

## A useful UI component, bar none


## A useful UI component, bar none


The Sidebar frame is a long awaited enhancement to the UI toolkit for Retool developers, enabling common UI patterns for lefthand navigation and filtering. You can use it in your Retool apps to execute a number of design patterns that will make your apps more usable.


I hope you enjoyed learning more about the Sidebar frame and Navigation component! Be sure to check the Retool blog tomorrow for our next 12 Days of Retool post on the newly launched Command Palette.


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
