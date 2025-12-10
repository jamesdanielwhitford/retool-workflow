*This blog post was published on March 04, 2024.*

# Problem solved: How to extract data from a PDF


PDF is an elegant little format. It does exactly what it says on the can, letting you display and exchange documents reliably, independent of software, hardware, or operating system.


But the portability comes at a cost. If you’re trying to do anything programmatically, PDFs aren’t exactly a friendly file format. They can consist of almost anything: unstructured data with different text encodings, embedded fonts, and images, making it challenging to extract data accurately and consistently. The format is designed more for presentation than data manipulation, so extracting content can be a massive headache, requiring specialized tools and approaches.


Luckily, there are ways around said headaches. Several libraries, tools, and techniques exist to get data out of PDFs with relative ease. Here, we’ll go through and show you how you can start to extract data from PDFs. The ones we’re going to cover today:


- Using language-specific libraries to pull content out of PDFs. In this case, the PDF.js library in JavaScript
- Using AI models to read and parse PDFs
- Using Retool to create an easy file uploader and reader and link the output to other components.


Let’s go!


## Using PDF.js to extract PDF Data in JavaScript


## Using PDF.js to extract PDF Data in JavaScript


[PDF.js](https://mozilla.github.io/pdf.js/) is the go-to library for this in the JavaScript ecosystem. (Check out [pypdf](https://pypdf.readthedocs.io/en/latest/) for a similar library in the Python world or the [pdf-reader](https://github.com/yob/pdf-reader) gem in Ruby.)


We can use this library with node by installing the [pdfjs-dist](https://www.npmjs.com/package/pdfjs-dist) package:


Be sure to install Node.js if you don’t already have it. Let’s get straight to the code:


Let's break down the code into its main components.


First, we have our imports. We need the `fs` module and the `getDocument` function from the `pdfjs-dist/legacy/build/pdf.mjs` module. The `fs` module is a part of Node.js core and allows you to interact with the file system, such as reading files, as we’re doing here. The `getDocument` function is a part of the `pdfjs-dist` library to load the document into the library.


From there, we want to set up some character maps (CMAPs), which are needed for PDFs that contain text in fonts that use non-standard encodings. These constants specify the location of the CMAP files and whether they are packed.


Then, we’ll read the PDF file, which we feed through the command line (accessed via `process.argv[2]`). The function uses the `fs.readFileSync` method to read the file synchronously from the file system and stores the data in a `Uint8Array`.


This array is then ready to be processed using the `getDocument` function. We pass this function an object with our data and CMAPs. (We can probably get away without the CMAPs in this instance as we’re just extracting basic text, but we’ll give `getDocument` the option anyway.) The loading and processing of the PDF document is asynchronous, so we’ll use the `await` call. Once all the text is extracted, we’ll concatenate it and print it to the command line.


We can call this function with:


We’re using the first page of Dickens’ classic [A Tale of Two Cities](https://www.gutenberg.org/files/98/old/2city12p.pdf) as our test subject. Running this code with that page gives us:


*A T A L E O F T W O C I T I E S Chapter 1 The Period It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity , it was the season of Light, it was the season of Darkness, it was the spring of hope, it was the winter of despair , we had everything before us, we had nothing before us, we were all going direct to Heaven, we were all going direct the other way—in short, the period was so far like the present period, that some of its noisiest authorities insisted on its being received, for good or for evil, in the superlative degree of comparison only . There were a king with a large jaw and a queen with a plain face, on the throne of England;*


And so on.


This is good and works, though it has some current limitations:


- The styling isn’t great. This isn’t an issue for most processing needs, but you might consider tidying up the text a little.
- You will need a lot more configuration once you get to anything more complicated.
- It’s limited to just processing a single PDF at a time. We can fix that by changing the code slightly to take a directory of PDFs as input and then iterate through the files in that directory.
- It’s just a CLI tool as-is. This is fine for analysts who like typing commands into computers, but for the point-and-click brigade, it’s less optimal.


Let’s fix this last issue by adding a simple web interface to our PDF extraction function. Create a file called server.js and add this code:


All we’ve done here is wrap our PDF extraction function in an [Express](https://www.npmjs.com/package/express) web server backend. When someone calls the /upload endpoint, they’ll run the extraction on whatever document they have uploaded. Of course, they need to upload something first. The [multer](https://www.npmjs.com/package/multer) library helps here, making uploading documents to a site easy.


We need a frontend so a user can add a document and see the results. Add a directory called ‘public’ and then an index.html file within it:


This creates a few UI components—a file uploader, a button, and a text field—we’ll need to help manipulate our document, and then it sends the document to that /upload endpoint. We can start our server with:


Then we can hop on over to localhost:3001 and do some extraction:


With that, we have a PDF extraction interface to start using. This is a good option, though again, it comes with trade-offs:


- Sorry, we’re still not styling. You should probably make the text look better on the screen.
- When you deploy this, you’ll have to think about ways to store uploaded documents for processing, such as in an S3 bucket.


But if you need a simple PDF extraction tool, you now have it.


## Using AI to read our PDF


## Using AI to read our PDF


Coding up a simple extraction tool is cool and all, but if you are not using AI in 2024, can you even call yourself a developer? (Well, of course you can—but [extracting unstructured data is a pretty popular AI use case](https://retool.com/reports/state-of-ai-2023).)


Let’s fix the above simple solution by complicating it and throwing GPT into the mix.


Here, we’re using a part of the OpenAI API called [Assistants](https://platform.openai.com/docs/assistants/overview). Assistants have “instructions and can leverage models, tools, and knowledge to respond to user queries.” If you’ve used the code interpreter in ChatGPT, you’ve been using an Assistant.


OpenAI is rolling out Assistants in beta. Here, we’re using the “retrieval” Assistant that lets you use external documentation as an input to the model to retrieve information. The flow in the code above is:


- Add a file to OpenAI and label it to be used with an Assistant.
- Create an Assistant with the `gpt-4-turbo-preview` model, the `retrieval` tool, and the uploaded document. You also need to give the Assistant instructions. Here, we’re telling the Assistant it’s a PDF extractor, but you could give it more specific instructions. (See our point about prompt engineering below.)
- Create a thread to chat with the Assistant and add a message to that thread with what you specifically want the Assistant to do. (*Can you extract everything from this page please?*)
- Set the Assistant running, then poll the retrieve runs endpoint to see when it has completed (the run doesn’t happen immediately–it’s queued. Here, we’re polling it every ten seconds until the status becomes “completed”).
- Then, extract the message from the Assistant.


That final step here gives us:


*Here is the extracted text from the page you requested:\n' +*


*     '\n' +*


*     '**Chapter 1\n' +*


*     'The Period**\n' +*


*     '\n' +*


*     'It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of Darkness, it was the spring of hope, it was the winter of despair, we had everything before us, we had nothing before us, we were all going direct to Heaven, we were all going direct the other way—in short, the period was so far like the present period, that some of its noisiest authorities insisted on its being received, for good or for evil, in the superlative degree of comparison only.\n'*


And so on.


What are the problems going to be here?


Cost can be an issue. Every time you request the OpenAI API, you incur a cost. This is small, but if you use this PDF extraction as part of a more extensive process, costs can creep up. Added to that, costs are also determined by what’s returned. Extracting much data or text from a PDF can incur more significant costs.


Another issue, which is essential if you’re uploading sensitive documents, is that you’re sending that data to OpenAI servers, where it may be used for training purposes. If you have sensitive or confidential data—for instance, you need to extract data from medical records—this can be a severe liability. [Read the fine print and act accordingly](https://retool.com/blog/engineering-managers-guide-to-ai-security).


The bigger problem with using AI in general here is that it’s sensitive to prompt engineering. Prompt engineering is the influence your prompt has on the output. Here, we have two prompts, one to create the Assistant and another to ask the Assistant to help:


Here, it did that. But it also added a little coda at the end:


> 'This page begins with the famous opening line of "A Tale of Two Cities" by Charles Dickens, describing the contradictory nature of the period leading up to the French Revolution, and provides a vivid picture of the conditions in England and France during the late 18th century.'


This is a helpful literary analysis, but not what we asked for. AI can’t help but be helpful—which makes it a good option if you don’t want the *actual* data or text from the PDF, but want the *insight *from that data/text. In that case, you can use AI to extract more information and meaning than you might be able to with a more straightforward tool.


## Using Retool


## Using Retool


If you need to build PDF extraction into your tooling, Retool can give you a straightforward way to do this with no code (unless you want to customize something), deployments, or S3 buckets for storage—just the tool you need.


To build this, we’ll use a component of [Retool AI](https://retool.com/products/ai), the [Convert document to text action](https://docs.retool.com/ai/guides/actions/document#convert-document-to-text). Within your app builder, you can hit the code menu button on the left-hand side and then add a new query. Name the query, choose “Retool AI” as the Resource, then “Convert document to text” as the Action.


Finally, create a file upload component and add that as the file source:


That’s it for the extraction. We could run it now, and it will work. But we want to build out the UI to mimic what we built above. To do so, we’ll add a button to trigger the query and a textbox to show the text. Then we can extract when we hit Extract:


Done. The styling of the extracted text is nicer than our homegrown version above, as well.


Importantly, though this is part of the Retool AI toolset, AI isn’t used in this part of the process—neither this text nor the original document has been sent to an AI model. The Convert document to text action is part of Retool AI because it’s a starting point for further processing of documents by AI. For instance, from here, you could summarize the text or ask the AI questions as part of the prompt: *“Was it the best of times?”*


## Unlocking PDFs


## Unlocking PDFs


PDFs have always been locked away, but with these options, you can start to access all the text and data in your PDFs. Depending on what you need from the extracted text, you have multiple options. Libraries give you great control over what you extract, but you have to do a lot of building. AI gives you insight but at the cost of needing to know what the model wants. Retool gives you a quick way to start extracting text and then using it within an AI pipeline for further insight.


*You can learn more about Retool AI and immediately get started with PDF extraction and AI workflows by signing up for Retool today.*
