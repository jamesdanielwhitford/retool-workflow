*This blog post was published on June 21, 2022.*

# Building a file picker component in React


In this post, we'll build an advanced file picker from the ground up, complete with drag and drop support.


The file picker will have the following features:


- The ability to choose a single file or a group of files
- Drag and drop functionality
- The ability to show the selected files and the option to remove them
- A progress bar to show upload progress


To play around with the finished code, check out [the sandbox](https://codesandbox.io/s/filepicker-new-forked-3mipw9) here.


## Getting started


## Getting started


Let’s get started by scaffolding a basic React project using [create-react-app](https://reactjs.org/docs/create-a-new-react-app.html).


Then, go to the newly created directory, install the requisite packages, and start the project:


This should finish installing all the packages that React needs and automatically start the development server at http://localhost:3000.

We'll need a few more libraries, so let's get those installed as well.


- [nanoid](https://github.com/ai/nanoid) : This small library is used for generating globally unique identifiers. The unique ids are used in the list view for displaying the selected files.
- [classNames](https://github.com/JedWatson/classnames)** :** A simple utility for joining classnames together.
- [axios](https://github.com/axios/axios)** :** Promise based HTTP Client for the Browser and Node. We are choosing to use axios instead of plain fetch to take advantage of [onUploadProgress ](https://github.com/axios/axios/blob/master/examples/upload/index.html), a special method property of Axios that gets called with a progress event. We will use this method to update the overall progress of the upload.


## Styling


## Styling


We will use CSS Modules for styling. A [CSS module](https://github.com/css-modules/css-modules) is a CSS file that is scoped locally by default for all class and animation names. Since we used create-react-app to scaffold the project, no extra installation or configuration is needed for CSS modules to work.


**User interface**


Let's look at how the component will look when finished and understand the different elements that make it up before we start building it.


- **Dropzone:** We can drop single or multiple files in this area. The Dropzone also responds to mouse clicks by displaying a file selection dialog.
- **Files List:** A simple list view that shows all of the selected files and allows us to delete them.
- **Progress Bar:** Shows the upload operation's overall progress.
- **Upload Files button: **Starts the upload process.


## Folder structure


## Folder structure


Create a components folder under the src folder where we’ll put our jsx and css module files.


Here are all of the components and their associated CSS modules that we’ll create in this folder:.



## Dropzone


## Dropzone


Let’s get started by first creating the **Dropzone component**, which is responsible for allowing our users to select files through a dialog window or by drag and drop.


The information about the chosen files is sent back to the root component, which is then in charge of both showing the file list view and managing the upload process.


To begin, we'll create a **Banner component**, which will serve as the primary user interface for selecting files to upload. The banner will have two uses: dragging and dropping files and choosing files from the file dialog.


Note that we are importing the dropzone css module as styles. This scopes the associated classnames to the css module.


The **Banner component** accepts two props for handling the click and drag and drop events on the Banner: functions for onClick and onDrop.


In the **handleDragOver **method, we call e.preventDefault() to prevent the default action for a dragover event, which is to set the dataTransfer.dropEffect property to “none”, which prevents the drop event from firing. Instead, we want to show a copy icon when a file is dragged into the banner. To do this, we use a native JS object, `[dataTransfer](https://developer.mozilla.org/en-US/docs/Web/API/DataTransfer)`, which holds the data that is being dragged during a drag and drop.


On the other hand, the handleDrop event just calls the onDrop function and passes the selected files to it.


Now that the Banner component is ready, let's use it in the Dropzone component we're going to build.


Note that since we are creating a "styled" file picker, we need to link clicking on the banner to actually clicking the file input button under. To do this, we use a ref.


The dropdown component has an input of type file defined.


Whenever the Banner component is clicked, we click the input, which in turn opens the File dialog for us. Let's go over the other attributes we have defined.


**type**: Defines the type of input and, in this case, the file.


**ref**: Used for manually triggering a click event on the input file.


**multiple**: Allows multiple files to be selected.


**accept**: The type of file accepted in this case is mapped to the accept prop we have defined for the component.


Finally, let's add the styles for the Dropzone component. This makes the dropzone component look a little more sophisticated and like the classical file selector, with a shadow card as background and a dashed border.


If all goes well, we should be able to see this view.


## Files list


## Files list


The Files list view displays the files that have been selected and includes an x button that removes the file from the list / uploader when clicked.


Before we begin building the Files list component, let’s first create a few icons for this component. We’ll need one for a check (“successfully uploaded”) and one for an x (“the clear button”).


Create two files in `file-picker/src`, check.js and clear.js.These files will hold the svg icons as React components.


Alternatively, we can use an icon library like [FontAwesome](https://fontawesome.com/icons).


With our icons defined, we can now use the following import to add the icon to any another component:


With that, let’s get started on our files list component.


The Files List component takes 3 properties.


- **files**: A collection of file objects. Each file object contains the file itself, along with the id.
- **uploadComplete**: Used to display a check icon next to every file item once the upload is complete. This will be set to true by the parent component once the upload process is complete.
- **onClear**: Function executed when a file is removed via the clear button.


Now let's add the styles for the FilesList component.


This code renders a list like below (once we upload a few files).


Now that we have all the parts we need, we will build the main root component (File Picker), which will hold both the Dropzone and the Files List.


## File Picker


## File Picker


The File Picker component, which includes both the Dropzone and the Files List component, is in charge of the following:


- Passing the selected files from the Dropzone component to the Files List Component.
- Preparing the data for upload.
- Executing the upload.
- Managing the state of the upload progress in percentages. This information will be used by the progress bar.
- Informing the list view when the upload operation is complete.
- Removing files from the list view when the clear operation is invoked from the list view.


The component accepts two properties.


- **uploadURL **- The URL to which the files will be uploaded
- **accept **- An array of strings specifying the criteria for file selection. Please refer to this[ link](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/input/file#unique_file_type_specifiers) for all acceptable strings. For example, ["image/png," "image/jpeg"]


Let’s start with a few states.


First off, we need to store the files that are selected via the Dropzone component.


Second, a state to indicate the start of the upload process.


Finally, a state that indicates the file(s) upload progress.


Let's set up a handler for saving the files selected through the Dropzone.


Next up, we need a handler for deleting files that are already selected.


We need to show the progress bar only when the upload process is happening. Let's create a memoized function to figure out whether the upload is done or not.


And now let’s do the same for whether the upload is complete:


As we talked about at the beginning of this tutorial, we will also use axios to add an upload feature. For this purpose, let's create a new method called handleUpload.


The code above builds the data using the FormData construct and uses the Axios library to upload files. [onUploadProgress ](https://github.com/axios/axios/blob/master/examples/upload/index.html)is a special method property of Axios that gets called with a progress event. We will use this method to update the overall progress of the upload.


Putting it all together:


Finally, the styles for the FilePicker component.


## File picker in action


## File picker in action


We'll use [http://dlptest.com/http-post/](http://dlptest.com/http-post/) to test our file uploads for demonstration purposes.


Browsers like Chrome block cross-origin requests due to security concerns. We can temporarily turn off the [CORS ](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)check while in development mode and let file upload requests go through.


Before running the tutorial app, allow Chrome to make a cross-origin request by following the steps outlined in this [article](https://stackoverflow.com/questions/3102819/disable-same-origin-policy-in-chrome). This step should only be used strictly during development, and it shouldn't be used to access websites or web apps in general.


## Conclusion


## Conclusion


That’s it! All the code is in [this sandbox](https://codesandbox.io/s/filepicker-new-forked-3mipw9) for your reference.
