*This blog post was published on December 14, 2022.*

# 12 Days of Retool: Eight Bits of Gaming


We've made it to day eight of the 12 Days of Retool! Yesterday, we learned about the useful [Big Fish Swimming](https://retool.com/blog/12-days-of-retool-seven-big-fish-swimming/) workflow, which you can use to track new customer signups. If you missed that post or any others during the 12 Days of Retool, a full list of all the previous posts are linked at the bottom of this page.


Today, we'll be learning about iframes, temporary state variables, and all the tools you need to build your very own 8-bit arcade Retool app. We've selected eight famous games for this list, including Super Mario Bros, The Oregon Trail, Pac-Man, and more!


You can view the [8-bit arcade here](https://retoolin.tryretool.com/embedded/public/b13a1372-edaf-4ea1-b59d-6993b54efece) and [download the app JSON here](https://gist.githubusercontent.com/cszhu/dfece40ab91a3a8a4b10117439cdc667/raw/d4bce9d7559a496dcadfe2f3986f0dc813b223fc/8-bits-of-gaming.json).

An arcade webpage built in Retool showcasing 8 popular video games.

## The building blocks of a simple arcade


## The building blocks of a simple arcade


There were a few components that went into building this little app. We'll go over each of them and talk about how they all work together.


- [iframe component](https://retool.com/components/iframe)
- [Local state variables](https://docs.retool.com/docs/temporary-state)
- [List view component](https://retool.com/components/list-view)


## Using iframes in Retool


## Using iframes in Retool


A wrapper for the [iframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe) HTML element is included in the [Retool component library](https://retool.com/components/iframe), and allows you to embed an HTML page inside your app. Each page has its own session history, document object, and content security policy. You can learn more about the [Retool IFrame component](https://retool.com/components/iframe) here.


The [Internet Archive provides list of games](https://archive.org/details/softwarelibrary_msdos_games) that they want to preserve for future generations. They also provide an option to embed a game on another web page using an iframe - here is the code they provided on the site to share [Super Mario Bros 3](https://archive.org/details/smb-3_202110):


I'm able to grab the URL ([https://archive.org/embed/smb-3_202110](https://archive.org/embed/smb-3_202110)) from the `src` property of the iframe tag above, and put it in the IFrame component in Retool:


Unfortunately, that wasn't enough to get my game in working order. As this iframe runs an emulator, it needed extra permissions from the document in order to function properly. Luckily, Retool's IFrame component allows me to easily toggle on the additional permissions required. Most of these are self-explanatory, but you can read more about them on the [IFrame component page](https://retool.com/components/iframe). I needed to enable **Downloads** and **Storage and cookies** in order for my emulator to work properly.


## Using state variables and List View


## Using state variables and List View


I wanted to be able to display 8 different video games within my tiny arcade page, but I wasn't exactly enthused at the prospect of copying and pasting the card components eight times. This is when I learned how [List View components](https://retool.com/components/list-view) could solve this problem elegantly.


A List View renders each item from an array of data, similar to how `forEach` or `map` [works in JavaScript](https://reactjs.org/docs/lists-and-keys.html). I had to create an array that held all the information I needed to dynamically display in the list component - the name, URL, and screenshot to display the game. I created a [temporary state variable](https://docs.retool.com/docs/temporary-state) to store [this array of data](https://gist.githubusercontent.com/cszhu/c10425db85c8fe032c03e74ec50b5ce8/raw/b218798c6876337eee423923299cf86d8335c51f/listOfGames.json) within the "Code" section of the Retool IDE.

You can see the raw JSON file of the array here.

Now I have all the data I need in order to successfully display the List View in my arcade!


## Linking it all together, and gaming away


## Linking it all together, and gaming away


The only thing left to do is to hook it all up to my arcade display. You can do this by accessing the local variable we set up above, `listOfGames`, and binding this data to the other UI components in the application.


There are a couple of ways you can implement the URL swap, but I decided to implement a `Play` button and [add an event handler](https://docs.retool.com/docs/event-handlers) to change the IFrame URL each time it was clicked. You can access which index you're on in the List View by accessing it via the [magic "i" variable](https://community.retool.com/t/how-to-access-index-in-a-listview/12370/3).


Item Value List View title `### {{listOfGames.value[i].name}}` List View image `{{listOfGames.value[i].pic}}` Play button event handler URL `{{listOfGames.value[i].url}}`


## Better than a Switch under the Christmas tree?


## Better than a Switch under the Christmas tree?


I hope you enjoyed learning more about the IFrame component in Retool! Combined with the List View component and a temporary state variable, we were able to celebrate some of our favorite games on a little arcade page. Come back to the Retool blog next week for our final four holiday hacks in the 12 Days of Retool.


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
