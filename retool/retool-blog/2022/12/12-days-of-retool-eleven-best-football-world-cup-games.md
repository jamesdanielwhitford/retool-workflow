*This blog post was published on December 21, 2022.*

# 12 Days of Retool: Eleven Best FIFA World Cup Games


Welcome back for day 11 of the 12 Days of Retool! Yesterday, we compiled a [list of ten videos](https://retool.com/blog/12-days-of-retool-ten-retool-videos/) that teach you something new about Retool. If you missed that post, or any other one during the 12 Days of Retool, a link for every post in the series can be found at the bottom of this page.


Today, we'll show you how to use the [Table Component](https://retool.com/components/table), [Video Component](https://retool.com/components/video), [Temporary state](https://docs.retool.com/docs/temporary-state), and [YouTube’s API](https://developers.google.com/youtube/v3/docs/videos/list) to build a custom video player to binge watch the highlights of the **Top 11 ranked games of 2022 FIFA World Cup**. We relied on [this article](https://theathletic.com/3920646/2022/12/18/qatar-world-cup-rolling-ranking/) from The Athletic to curate the most exciting games from the World Cup. It’s subjective of course, so if you don’t agree with the rankings, feel free to do your own version using this Retool app [JSON](https://gist.githubusercontent.com/ajot/ebae686b13171b5f610271f2702b0908/raw/26df08d374c37d54ac47c8abce43fed0ad4a00e6/Top_2022_World_Cup_Football_Games.json) export, and this [CSV](https://gist.github.com/ajot/7f46b94b73d1be4f18576d21a66b086a) for the underlying data.


Here’s how the final app looks - you can also see the app in action [here](https://ajot.retool.com/embedded/public/85f468b6-7a83-47a3-a2be-5c1bf8069d2c).


## How it works


## How it works


The Table component serves as the main navigation allowing the user to select a row, and load the video highlights for that game in the Video Component above the table. The data in the Table component is loaded from a custom [Top 2022 World Cup Games REST API](https://retoolapi.dev/eBe80z/top_2022_world_cup_games) we created using this [CSV to API Generator](https://retool.com/utilities/generate-api-from-csv). The meta data in the right sidebar is loaded simultaneously using a combination of querying the custom API, and the YouTube API.


## The kickoff


## The kickoff


To kick things off, we create a [Resource](https://docs.retool.com/docs/resources) for our custom API using [this endpoint](https://retoolapi.dev/eBe80z/top_2022_world_cup_games) as shown below.


## Populate the table with game data


## Populate the table with game data


Once we have the resource created, we can create a new Retool app to consume it. There, we will create a new query called `getDataFromRESTAPI` that connects to the Resource we created earlier.




We will now connect this query to the Table component by editing the Data property of the table to reference the data returned by this query - `{{ getDataFromRESTAPI.data }}`.




This will automatically load the table with the data from our REST API.


## Did you see the highlights?


## Did you see the highlights?


Next, we will use the URL field returned by the API for each of these games to load up the video in the Video Component. The behavior we are going for is that the user should be able to select a row in the table, and the highlights for the selected game should be loaded into the Video Component. To do that, we will edit the Video URL Property for the Video Component to - `{{table1.selectedRow.data.url}}`.



## Show the metadata


## Show the metadata


We are now done with the basic functionality for this app, but let’s add some metadata for the selected video in our right sidebar. To do that, we will use a Container Component, and nest a Text Component (to show the teams), Text Area (to show a description of the game), and another Text Component (to show the result of the game).


## Show the ranking in the Container title


## Show the ranking in the Container title


We will edit the value property of the Text component to - `## {{table1.selectedRow.data['ranking']}}` using a bit of markdown to structure the content, and some custom text color configuration.



## Show the game info in the Text Component


## Show the game info in the Text Component


We will edit the Value Property of the Text Component to reference the team info from the selected row in the table, as shown below:



We will do the same for the **Result**.


## Tell me more about the game


## Tell me more about the game


Our custom API does not include the description of the game, so we decided to use YouTube API to get summary of the game from the video description.


To do that, we need the video ID of the selected row in the table, and then pass that to the YouTube API. We will create a temporary state to store the value of the Video ID currently selected in the table.




Set the `Initial Value` Property of the Temporary state variable - `selectedVideoID` to the Video ID extracted from the URL of the selected row - `{{table1.selectedRow.data.url.split('=')[1]}}` using JavaScript’s [split()](https://www.w3schools.com/jsref/jsref_split.asp) method.




Now that we have the Video ID of the selected row in our temporary state, we can query that using the [YouTube API](https://gist.github.com/ajot/7f46b94b73d1be4f18576d21a66b086a).


## Create a new Resource for YouTube API


## Create a new Resource for YouTube API


To get the description of a YouTube video using the YouTube API, we will use the [videos.list](https://gist.github.com/ajot/7f46b94b73d1be4f18576d21a66b086a) method and specify the id parameter with the YouTube video ID of the video we want to get the description for. To do that, we will create a new resource for YouTube’s video endpoint.



We will then create a new query for this resource - `getMetaDataFromYouTubeAPI`, and add some URL parameters. We will set the `id` parameter to the temporary state variable we created earlier. We will also create a parameter called `part`, and set that to `snippet`.


That’s it. You can now hit Preview, and cycle through the top 11 games of 2022 World Cup in the comfort of your very own Retool app. Here's the [live app](https://ajot.retool.com/embedded/public/85f468b6-7a83-47a3-a2be-5c1bf8069d2c) again if you would like to give it a try now.


## Replay


## Replay


Today, we showed you how to use the Table Component, Video Component, Temporary State, and YouTube’s REST API to build a custom video player for watching the highlights of the 11 best FIFA World Cup games. Hopefully, you found this hack useful, and it helped you unlock some new use cases for your apps.


Below, you'll find a list of every post from the 12 Days of Retool. Make sure to swing by tomorrow for our final post in the 12 Days of Retool series.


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
