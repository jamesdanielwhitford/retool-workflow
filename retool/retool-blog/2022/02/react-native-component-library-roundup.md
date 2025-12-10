*This blog post was published on February 26, 2022.*

# React Native component library roundup


You *could* build all of your own React Native components, or you could use the wonderful libraries that your fellow developers have kindly open sourced. This post will run through some of the most popular component libraries for React Native—both general purpose (sets of buttons, containers, etc.) and specialized (camera, chat, maps, etc.).


Now, ideally, as responsible developers, when choosing between component libraries, we’d take several hours to *rigorously* evaluate them all along some standard guidelines and pick whatever fits our needs best. In reality, it’s usually more of a “well, this one seems to work” kind of decision. To make it more rigorous but less time consuming, we’ve organized this roundup in a way that focuses on what’s important, along with links to docs and related content you can read yourself.


## General purpose component libraries


## General purpose component libraries


General purpose component libraries in React Native give you full sets of components, generally 20+ of them, that you can assemble full fledged UIs out of; think buttons, containers, text, badges, etc. There are a bunch of these out there (we found 7), and they’re all *relatively *similar, so teams usually pick whatever matches their stylistic preferences or has a specific component they’re looking for. All of the libraries in this post are free to use.


## NativeBase


## NativeBase


[NativeBase](https://nativebase.io/) is arguably the most polished React Native component library on the list. It has 17k stars [on GitHub](https://github.com/GeekyAnts/nativebase) and is pretty actively maintained (150+ releases since 2016). The library is built by [Geekyants](https://geekyants.com/), a design and dev studio. They also maintain a [public roadmap](https://nativebase.io/roadmap) for NativeBase, plus a [Discord](https://discord.com/invite/TSgCw2UPmb) with 1K+ members.



The quality of NativeBase’s site and docs is impressive (not exactly an objective measure, but hey). They also offer a free [Figma design kit](https://www.figma.com/@nativebase) for doing mockups before you actually use their components.


NativeBase is utility first, which means they follow a [Tailwind-like](https://tailwindcss.com/) approach for styling your components. Traditionally, you’d build your components, apply CSS classes to them, and define those classes however you’d like in a separate file. In NativeBase, you apply semi-human-readable styles to every component inline.


Here’s a modified example from [their docs](https://docs.nativebase.io/utility-first):


NativeBase is also highly *themable*. They support what they call “design tokens” which you might be familiar with as a sort of CSS variable. You can define sets of primary colors, default spacing, padding—you name it—and then reference those in your utility classes.


Finally, NativeBase [has Expo support](https://docs.nativebase.io/install-expo) if you’re using it as your build system, and supports rendering across both mobile and web. So if you’re working with [react-native-web](https://github.com/necolas/react-native-web), NativeBase components will work on your web previews as well as your native ones. We use NativeBase at Retool for our mobile product and love it!


## React native elements


## React native elements


React native elements is the most *popular* component library for React Native, with over 22K stars [on GitHub](https://github.com/necolas/react-native-web). Releases are a bit more infrequent than Nativebase (75 at the time of writing), but the codebase is highly community driven, with almost twice the number of contributors as Nativebase.



To install React native elements, you’ll actually need to install 3 packages via npm – `react-native-elements, react-native-vector-icons, and react-native-safe-area-context` (not sure why they don’t just set these as dependencies). The documentation is a bit less polished than Nativebase (more typos, less consistency, etc.).


There are 30 components in the docs, some of which are ported from external component sets, and some of which are just strangely specific (e.g., this [Airbnb rating component](https://reactnativeelements.com/docs/airbnbrating)). Some of my favorite unique ones, outside of the normal buttons and lists:


- The [BottomSheet](https://reactnativeelements.com/docs/bottomsheet), a button that brings up a modal from the bottom of the screen
- The [FAB](https://reactnativeelements.com/docs/fab), a floating action button with a fixed position as the user scrolls
- The [PricingCard](https://reactnativeelements.com/docs/pricingcard), which is, well, a pricing card


For theming, React native elements has a [specific (and complex) structure](https://reactnativeelements.com/docs/customization) for how you can customize components in the library.


One approach is using composition, where you create “meta” components composed of the base component using specific style props (e.g., `<BlueButton>` which is just `<Button color=”blue”>`). As that can get pretty tedious for large component sets, you can also apply themes across an entire set of components via a dictionary using the ThemeProvider.


React native elements [supports](https://reactnativeelements.com/docs/web_usage) using react-native-web for rendering in the browser and [works with Expo](https://reactnativeelements.com/docs/troubleshooting#using-an-expo-app-create-react-native-app-or-expo-xde).


## React Native Paper


## React Native Paper


For those Material Design fans among us, React Native Paper is a component library for React Native that’s Material Design compliant, and indeed looks like what you’d expect from something on Android:



It has almost 9K stars [on GitHub](https://github.com/callstack/react-native-paper), plus [a Discord](https://discord.com/invite/zwR2Cdh) with 4K members. Like Nativebase, React Native Paper is developed by a React Native dev shop, named [Callstack](https://www.callstack.com/). They have a nice [showcase section](https://callstack.github.io/react-native-paper/showcase.html) in the docs where you can see apps built with React Native Paper.


The docs list [34 components](https://callstack.github.io/react-native-paper/), although some contain multiple sub-components (e.g. several sizes in the Typography section). A few fun ones:


- A [Portal component](https://callstack.github.io/react-native-paper/portal.html) for rendering components elsewhere in the parent tree
- A [Surface component](https://callstack.github.io/react-native-paper/surface.html) for adding depth via box shadows
- A [TouchableRipple component](https://callstack.github.io/react-native-paper/touchable-ripple.html) that acts as a wrapper to add ripple animations


[Theming](https://callstack.github.io/react-native-paper/theming.html) works in a similar way to React native elements, with options for per-component customization or broader theme objects.


React Native Paper [supports deploying via Expo](https://callstack.github.io/react-native-paper/getting-started.html) and using [react-native-web](https://callstack.github.io/react-native-paper/using-on-the-web.html).


## React Native UI Kitten


## React Native UI Kitten


A strange name perhaps, but a force nonetheless, React Native UI Kitten has almost 9K stars [on GitHub](https://github.com/akveo/react-native-ui-kitten). The ecosystem is quite a bit smaller than other component libraries on this list (<30 releases, <50 contributors) but the library is pretty full featured. It’s based on the [Eva Design System](https://eva.design/), which is a set of purchasable design templates (although this library is free).


The UI Kitten site talks a bunch about [Runtime Theming](https://akveo.github.io/react-native-ui-kitten/docs/guides/runtime-theming#runtime-theming), or the ability to change your component themes during runtime. Outside of adding a dark mode toggle to your app, I’m not sure what else this would be particularly useful for. The [component set](https://akveo.github.io/react-native-ui-kitten/docs/components/components-overview) in the docs is pretty standard and no frills—buttons, modals, forms, etc.


React Native UI Kitten supports running on the web, but [it’s experimental](https://akveo.github.io/react-native-ui-kitten/docs/guides/running-on-the-web#running-on-the-web).


## Honorable mentions


## Honorable mentions


Beyond the four most popular React Native component libraries covered above, there are a lot more out there—if any of the above don’t satisfy your needs, here are a few more worth checking out:


- [RNUI](https://wix.github.io/react-native-ui-lib/) – from Wix, 4K stars, a lot of components (60+), supports RTL
- [Teaset](https://github.com/rilyu/teaset) – 2.8K stars, pretty barebones
- [Shoutem UI](https://github.com/shoutem/ui#:~:text=Shoutem%20UI%20is%20a%20set,be%20both%20composable%20and%20customizable.) – 4.7K stars, has some basic animation built in



Most component libraries have a section at the bottom titled “which is the best” but we will not be doing that here, since it’s a nonsensical concept. Every project—yes, yours too—is different and you know your constraints better than anyone. The goal of this post is to get the information you need on paper—the judgment is yours.


## Special purpose component libraries


## Special purpose component libraries


Outside of general purpose component libraries (buttons, modals, etc.) teams use special purpose libraries for things like maps, routing, and chat. This section will run through popular component libraries for specific pieces of your app.


## For animations: Lottie


## For animations: Lottie


Masochists may enjoy building animations from scratch on mobile, but for the rest of us, there’s [Lottie](https://github.com/lottie-react-native/lottie-react-native). You might not think of animations as a *component* library, but Lottie is basically a React Native wrapper around [Adobe After Effects](https://www.adobe.com/products/aftereffects.html), exposed as a single component. [Here’s how it works](https://betterprogramming.pub/how-to-create-animations-with-lottie-react-native-788a87cf8d94):


You import your animation content from an external file, and can use JavaScript to programmatically control and interact with it. For example, you might want to keep the animation going until a fetch Promise is resolved (a loading screen). The `LottieView` component has a bunch of props (an onAnimationFinish handler, speed prop, etc.) that you can work with based on whatever else is going on in your code. You can read more in the [API docs here](https://github.com/lottie-react-native/lottie-react-native).


The lottie-react-native package has almost 15K stars [on GitHub](https://github.com/lottie-react-native/lottie-react-native) and was originally developed (and now maintained) by Airbnb. [Installation can be a bit hairy](https://medium.com/react-native-training/lottie-react-native-tutorial-162d91840720) for cross platform use.


## For maps: react-native-maps


## For maps: react-native-maps


If you’re building any sort of map into your React Native app, react-native-maps might be a good choice. It’s a series of components—like a `<MapView />` and `<Marker />` among others—for creating map-based experiences on mobile.


The core component in react-native-maps is the [MapView](https://github.com/react-native-maps/react-native-maps/blob/master/docs/mapview.md); basically everything is a child that gets rendered on top of it. The MapView component has a few useful props, namely a region that you can use to focus the “camera” as it were (which is also coincidentally its own prop). Here’s an example from their docs of rendering a MapView with a dynamic region stored in state, modified by yours truly to use a hook:


You can render lists of markers, overlay heatmaps, draw arbitrary polygons and lines, and even add callouts. And if any of this is interesting to you, React-native-maps is [actively looking for maintainers](https://github.com/react-native-maps/react-native-maps/issues/3564).


## For routing: React Navigation


## For routing: React Navigation


[React-navigation](https://reactnavigation.org/) is a popular (20K stars on GitHub) library for routing in Expo / React Native apps. One of the things that can throw newer developers to React Native is that there’s no concept of the history stack, like you’d expect in a browser; instead, you need to worry *yourself* about storing state related to the previous screen, next screen, etc. React-navigation helps solve that by allowing you to [define a sort of master structure for your app](https://reactnavigation.org/docs/hello-react-navigation), usually at the app route, that points to external components:



The NavigationContainer and Stack components structure your app and allow react-navigation to build that history stack. You can also pass through [additional props](https://reactnavigation.org/docs/hello-react-navigation#passing-additional-props) to these screens. If you’ve used NextJS or a similar framework for web, this is *roughly* approximating the folder structure you’re used to in /pages, with more customizability plus out-of-the-box support for that signature “slide” effect we love so much on mobile. You also get components for [a header](https://reactnavigation.org/docs/headers), [bottom bar](https://reactnavigation.org/docs/bottom-tab-navigator), and [drawer](https://reactnavigation.org/docs/drawer-navigator) UI-wise.


React-navigation is built and maintained by Expo and [SoftwareMansion](https://swmansion.com/).


## For chat: React native gifted chat


## For chat: React native gifted chat


[React-native-gifted-chat](https://github.com/FaridSafi/react-native-gifted-chat) is a UI component for, you guessed it, building out chat experiences on mobile. They’ve got 11.5K stars on GitHub and 100+ community contributors. If you follow their data model / schema for designing messages and users, it’s pretty much a one component show:


Their docs have a link to [a working demo here](https://github.com/FaridSafi/react-native-gifted-chat/blob/master/App.tsx).



The library supports replies and quick replies, multimedia messaging, videos, and even sent and received checks. You don’t have a ton of UI flexibility as the API is basically just one giant component, but if you’re looking to build something quickly it’s quite nice.


## For camera: React native vision camera


## For camera: React native vision camera


[React-native-vision-camera](https://mrousavy.com/react-native-vision-camera/) is a set of UI components for building camera-related features into your React Native apps. The library currently supports photo and video, customizable FPS, [frame processors](https://mrousavy.com/react-native-vision-camera/docs/guides/frame-processors), smooth zooming, and HDR/night mode. It’s basically a single component—`<Camera />`—with a lot of props like relative position, booleans for features like having flash or zoom, min and max zoom factors, etc.


A basic implementation might look [something like this](https://mrousavy.com/react-native-vision-camera/docs/guides/lifecycle):



If you’re using react-navigation, you can even [pause the camera](https://mrousavy.com/react-native-vision-camera/docs/guides/lifecycle#usage-with-react-navigation) when a user navigates to another screen. The library is on the smaller side, with [2.2K stars](https://github.com/mrousavy/react-native-vision-camera), and built mostly by a [single maintainer](https://twitter.com/mrousavy).


## For snapping carousels: React native snap carousel


## For snapping carousels: React native snap carousel


For whatever reason, the snapping carousel has become a standard UI pattern on mobile:



If you’re looking to add something just like this to your app, [react-native-snap-carousel](https://github.com/meliorence/react-native-snap-carousel) is your library. You define the carousel “back end” so to say with an array of objects containing things like title, text, background, etc. Then you pass it through to the Carousel component:


They have a working example you can mess with [here](https://snack.expo.dev/@vitkor/carousel-simple-example). The library has 9K stars on GitHub. There are a few [known issues](https://github.com/meliorence/react-native-snap-carousel/blob/master/doc/KNOWN_ISSUES.md) around Android debugging you’ll need to get around.


Did we miss something? Working on a React Native component or component library you’d like to see here? Let us know [@retool](https://twitter.com/retool).

