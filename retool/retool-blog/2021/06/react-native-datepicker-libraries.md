*This blog post was published on June 07, 2021.*

# The best React Native datepicker libraries in 2024


Datepickers are one of the most common, non-trivial UI components. They are particularly important for apps that involve any type of booking, like hotels, reservations, and flights, or any product that requires a date input, such as date-of-birth. Datepickers show the user they’ve chosen the right date while avoiding any confusion across global date format differences.


While React web applications have always relied on third-party date picker libraries, React Native apps used to have a native date-picker API for Android and iOS (named [DatePickerAndroid](https://reactnative.dev/docs/datepickerandroid) and [DatePickerIOS](https://reactnative.dev/docs/datepickerios) respectively). However, both were deprecated, with the framework instructing developers to use community packages instead.


With that in mind, we reviewed the most popular community React Native datepicker libraries. We’ll discuss the pros and cons of each library, share each one's popularity stats, and outline what projects each library is best suited for. As a forewarning, the names of these libraries are *very* similar. They also share *very* little variance compared to our [React map library breakdown](https://retool.com/blog/react-map-library). But by the end of this post, you’ll be able to identify which datepicker library you should use for your project.


*This article was originally published in Sept. 2021. It's been updated for 2024.*


## React Native DateTimePicker


## React Native DateTimePicker


**GitHub Stars: **2.3K


**NPM weekly downloads: **407.1K


**Compatible with Expo? **Yes


**License: **MIT


Overall, [React native DateTimePicker](https://www.npmjs.com/package/@react-native-community/datetimepicker) is the most successful library in the space. It has the most NPM downloads and the second most Github stars (and is the main dependency of this metric’s leader). The library is part of the react-native-community Github group, a popular, well-trusted organization that vets and publishes React Native libraries. While the group [is actively looking for collaborators and financial backers](https://github.com/react-native-datetimepicker/datetimepicker), there [is very active development](https://github.com/react-native-datetimepicker/datetimepicker/commits/master/) on the library.


React Native DateTimePicker uses the native system components under its hood. For most, these should be very familiar aesthetically:

Image courtesy of LogRocket

React Native DateTimePicker is notably compatible with [Expo](https://expo.dev)—a popular React Native build environment—and is part of the [Expo Managed Workflow](https://blog.expo.dev/expo-managed-workflow-in-2021-5b887bbf7dbb?gi=543a10c053fe).


React Native DateTimePicker is an extremely feature-packed library, with support for custom calendars, theme variants, locales, date maxes and mins, and custom minute intervals.


**How do I use React Native DateTimePicker?**


To install React Native DateTimePicker, first install the package and the relevant cocoa pods for iOS (unless using Expo):


If you are using Expo, instead do:


Then, simply import the package and implement in JSX:


## react-native-modal-datetime-picker


## react-native-modal-datetime-picker


**GitHub Stars: **2.9K


**NPM weekly downloads: **283.6K


**Compatible with Expo? **Yes


**License: **MIT


[react-native-modal-datetime-picker](https://github.com/mmazzarolo/react-native-modal-datetime-picker) (whew, what a mouthful, perhaps RNMDP for short) is a library that makes it easy to display a date-picker inside a modal, darkening the rest of the page.


Notably, RNMDP leverages React-Native DateTimePicker under the hood—and every RNMDP NPM weekly download *also *contributes to React-Native DateTimePicker’s numbers. 


RNMDP simply makes it easy to put the date-picker in a modal. For some, this is particularly useful (evidenced by its slightly higher Github stars). For others, an already implemented modal library may be a better option.


RNMDP is also compatible with Expo. Given the dependency, it also is using the native iOS and Android date-time UI under the hood.


*ignoring React as a dependency.


**How do I use react-native-modal-datetime-picker?**


For non-Expo projects, install the package and the react-native-modal-datetime-picker dependency:


For Expo projects, instead install it via Expo’s CLI:


Then, to use the package:


## React Native Date Picker


## React Native Date Picker


**GitHub Stars: **2.1K


**NPM weekly downloads: **162.6K


**Compatible with Expo? **No


**License: **MIT


React Native Date Picker is another option outside of the react-native-community ecosystem. It has scored a commendable 2.1K GitHub stars, has over a hundred thousand NPM weekly downloads, and operates under an MIT license. And, contrary to some outdated guides, it's compatible with Expo via [Developmental Builds](https://docs.expo.dev/development/introduction/) without the need for a [config plugin](https://docs.expo.dev/config-plugins/introduction/).


React Native Date Picker works differently from previous options—it uses the iOS native date-picker but emulates a similar interface for Android. This is ideal for developers that want a more unified experience across both operating systems.


**How do I use React Native Date Picker?**


To install React Native Date Picker, start by installing the package:


Next, install the iOS cocoa pods (unless using Expo):


Then, you can implement react-native-date-picker in a similar fashion to DateTimePicker:


## Choosing the right React Native datepicker


## Choosing the right React Native datepicker


There are three excellent options for using datepickers in React Native. It comes down to two questions:


- **Do you want an unified look and feel across iOS and Android?** If so, you should use [React-Native-Date-Picker](https://github.com/henninghall/react-native-date-picker). 
- **Are you looking for something that uses native components?** Then you should use [React-Native DateTimePicker](https://www.npmjs.com/package/@react-native-community/datetimepicker) for inline components or [React-Native-Model-Datetime-Picker](https://www.npmjs.com/package/react-native-modal-datetime-picker) for built-in modal support.


Now that you've chosen a datepicker, it's time to add it to an app. [Sign up for a free Retool account](https://login.retool.com/auth/signup) and start building today.
