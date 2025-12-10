*This blog post was published on May 04, 2023.*

# Retool + Square: Create your own ticket-selling dashboard


Remember when the shortage of Taylor Swift tickets led to a [Senate Judicial meeting](https://www.npr.org/2023/01/24/1150942804/taylor-swift-ticketmaster-senate-hearing-live-nation) on the state of the ticketing industry? Maybe if Taylor was using Square and Retool, President Biden wouldn't have had to [release a tranche of tickets](https://unicorn.computer/president-biden-announcees-emergency-release-from-strategic-taylor-swift-ticket-reserve) from the nation's strategic reserve.


In this tutorial, I’ll guide you through the process of building a lightweight ticket-selling dashboard that's both powerful and easy to create. With the help of Square's Payment APIs and Retool's intuitive drag-and-drop interface, you'll be able to create a customized ticket-selling experience that specifically caters to your use case. Whether you're a beginner developer or a JavaScript veteran, by the end of this tutorial you should have the skills to make this application as your own.


Here is the [JSON](https://gist.github.com/cszhu/81f1bdbf78b5a7b649af67b14910cd87) export for the application—feel free to [import it](https://docs.retool.com/workflows/guides/import-and-export) to your own Retool instance to try it out. However, you'll still need to set up your own Square API Resource as described below.

This is the application we're building. Here's the JSON if you want to import and try it out yourself.

## Prerequisites


## Prerequisites


Before you begin this tutorial, ensure that you have:


- [A free Retool](https://login.retool.com/auth/signup?plan=free) instance
- [A Square Developer account](https://developer.squareup.com/us/en) with API access enabled
- Basic knowledge of Retool, JavaScript, and the Square API


**Setting up your Square API resource**


The Square APIs are easy to use and have [fantastic documentation](https://developer.squareup.com/docs). They also have a very neat [API Explorer](https://developer.squareup.com/explorer/square) and even a [GraphQL Explorer](https://developer.squareup.com/explorer/graphql) to help you navigate and test your API calls. In your Retool [Resources](https://docs.retool.com/docs/resources) section, create a new Resource under `REST API` and create a new Square connection.

First, we create a new Resource of the REST API type for Square

This is where we input the authentication for our API connection. You can find your own [Square access token](https://developer.squareup.com/docs/build-basics/access-tokens) by navigating to the [Apps Homepage](https://developer.squareup.com/apps) of your Square Developer Account. Click on the application that you want to develop, and under Credentials, simply copy and paste the code that is in the Sandbox Access token. You'll need this for the next step.

Grab your Sandbox Access token from your Square App Credentials dashboard.

Navigate back to the Retool Resource query where we're setting up our Square API connection, and fill out the following fields like so:


- Base URL: [https://connect.squareupsandbox.com/v2/](https://connect.squareupsandbox.com/v2/)
- HeadersAuthorization: Bearer <TOKEN>Content-Type: application/json


- `Authorization: Bearer <TOKEN>`
- `Content-Type: application/json`

Then, we fill out the sections as outlined here.

After you set this up and test the connection, we can move forward with creating our Resource Queries in our Retool app, which will use this connection in order to make API calls.

List of the queries we will be making

Create a new Retool application with the Square Resource as a connection. In the bottom left of the canvas, we will create 4 new resource queries. I've added my own temporary variable to store the list of events I want to sell tickets to as well.

We'll use four APIs in our application today:


- [listPayments](https://developer.squareup.com/reference/square/payments-api/list-payments)** - **`GET` `https://retool.com/payments/`
- [createOrder](https://developer.squareup.com/reference/square/orders-api/create-order) - `POST /locations/{location_id}/orders/`
- [searchOrders](https://developer.squareup.com/reference/square/orders-api/search-orders) - `POST/v2/orders/search`
- [retrieveOrder](https://developer.squareup.com/reference/square/orders-api/retrieve-order) - `GET /v2/orders/{order_id}`


We won't go over each one in-depth, but we’ll talk a bit about the ones that need a bit more context.


**createOrder**


The createOrder API is used to create a new order, and there are a few things we need to add in order to make sure it works correctly. The first thing you'll need is to find a *Location ID* in your account. Each account comes with a default test location, so if you don't know your location ID, use the [API Explorer to query the Locations endpoint](https://developer.squareup.com/explorer/square/locations-api/list-locations) and find out the ID of the location you want to be creating orders from. You'll need to put this location ID in the URL of your POST request.


Next, in the body JSON, you'll need two fields. The first is an **idempotency_key**. You'll need a unique one for each transaction. Personally, I've used this simple JavaScript to generate a random string of numbers:


The next item you'll need in your body is the `order`, which I've filled with dummy data to hit our sandbox endpoint:


**searchOrders**


This is also a `POST` request, but make sure you have the following fields filled out in your Body JSON to make it work:


- `Return_entries`: `true`
- `Limit`: `20` (You can set this to whatever you want)
- `Location_ids`: `[LOCATION_ID]`


**retrieveOrder**


This is a GET request that's used to give you more detailed information about an order given an order ID. Note that you need the specific order ID in the URL to actually make this request. I'll go into more detail on how I got this to query dynamically in the dashboard below.


## Setting up the Retool app


## Setting up the Retool app


First, you'll need to create a new Retool app and set up the basic structure of the dashboard. Add a Tabbed Container component with two main views: 'Buy Tickets' and 'View Orders'. These views will have different components and interactions for ticket purchasing and order management, respectively. You may need to navigate between these views in the app as you work through the tutorial, so keep this structure in mind as you follow along.

**Buy Tickets view**


Now that we've set up our Square APIs and resource queries, we can move on to building the front end of our application in Retool.


1. First, add a [ListView component](https://docs.retool.com/apps/reference/components/list-view) in your "Buy Tickets" tab to display the events for which tickets can be purchased. Populate the ListView with relevant information about each event, such as its name, date, and available ticket types. Currently, I'm using a [temporary state](https://docs.retool.com/queries/guides/store-temporary-data) to store this information, but I highly recommend connecting your own database or trying out [RetoolDB](https://docs.retool.com/self-hosted/guides/retool-database) for this purpose.


Here's the JSON of my `listOfEvents` object:

What each item in the Form maps to in the event list JSON

2. Each event listing is actually a [Form component](https://docs.retool.com/forms) I've added to the ListView container, which automatically comes with a submit button that we've renamed to "Purchase". Add an [event handler](https://docs.retool.com/apps/guides/interaction-navigation/event-handlers) to run a Custom Script onto the submit button so that it automatically runs your Create Order API call on click.


3. When clicking the button, send an API request to Square's 'Create Order' endpoint using the event information stored in your temporary state variables mentioned above. This will submit the order and initiate the payment process.


- Note that the [additionalScope](https://community.retool.com/t/how-to-use-additional-scope-additionalscope-in-your-queries/13343) context is used to pass the index of the current ListView object, as well as the number of tickets the user wants, to the API.


**View Orders view**


1. In the 'View Orders' tab, use the Square API's 'Search Orders' endpoint to fetch a list of all orders at the specified location. Throw that data into Retool’s brand-new[ Table](https://docs.retool.com/apps/reference/components/table) component.


2. Use this table to display a full list of orders, including essential details like order ID, event name, and item type.



3. Add a *View Details* button next to each order by creating a [new custom column](https://community.retool.com/t/using-custom-columns/13985) on the table. I used a `Tag` type column, but you can use a text, link, or even an image. When clicked, this button will send an API request to Square's 'Retrieve Order' endpoint via an event handler, fetching the full order details to display in a [modal](https://docs.retool.com/apps/reference/modal).


- In order to dynamically query the API endpoint every time I click on the table cell, I simply use `{{ordersTable.selectedRow.order_id}}` in the URL for the resource query. This selects the `order_id` of the row that I just clicked, and seamlessly transfers that data to the API request directly.

The URL of the API request

4. Create and fill out a Modal component to display the fetched order details when the 'View Details' button is clicked. I'm using a [Key-Value component](https://docs.retool.com/apps/reference/components/key-value-legacy) to display the information listed.


**Testing and finalizing your dashboard**


Once everything is set up, thoroughly test the app by purchasing tickets for different events and checking the order details in the 'View Orders' tab. Ensure that all API requests are functioning correctly and that the user experience is smooth and intuitive.


**Conclusion**


Congratulations—you've now built a lightweight ticket-selling dashboard in Retool using Square as the payment processor. This solution helps reduce those notorious ticketing fees while offering a smoother user experience for organizers. Building the dashboard also puts you in control, so you can customize your sales system to look and behave just how you like.


This is just one example of how you can integrate Retool with the Square APIs to create your own application that processes Square payments. You can extend this application to accept payments however you want, whether it be a donations platform like Patreon using the [Subscriptions API](https://developer.squareup.com/reference/square/subscriptions-api), creating and selling gift cards via the [Gift Cards API](https://developer.squareup.com/reference/square/gift-cards-api), or managing all your customer's loyalty with the [Loyalty API](https://developer.squareup.com/reference/square/loyalty-api). You can now easily integrate these into your Retool app to build whatever you need to build.


*Want to learn more about how to build other cool applications in Retool? Check out our new Retool + Census integration, GPT-4 in Workflows, and join our Discord to connect with other Retool developers.*
