# Accept digital signatures

Learn how to accept and upload signatures in mobile apps.

You can use the [Signature](/mobile/reference/components/forms/signature) component in mobile apps to collect digital signatures from customers.

## Collect a signature

Add the Signature component to the canvas then press the signature to present the input field. The component uses landscape orientation by default to maximize the available space.

The Signature component temporarily saves a captured signature in PNG format as a [blob](https://en.wikipedia.org/wiki/Object_storage) with a `blob:` or `file://` URI string. You can reference this blob elsewhere in your app (e.g., to preview in an [Image](/mobile/reference/components/media/image) component) or upload captured signatures to a data store.

## Save uploaded signatures

Retool recommends saving signatures with [utils.getDataByObjectURL()](/queries/reference/libraries/utils#utilsgetdatabyobjecturl), which converts blobs into a [Base64-encoded string](https://en.wikipedia.org/wiki/Base64).

You can reference the `value` property of Signature in queries to upload and store the signature in a data store, such as Amazon S3 or [Retool Storage](/data-sources/quickstarts/retool-storage).

### Upload a signature to Retool Storage

To save a signature to Retool Storage, add a JavaScript query to convert the blob URL to a Base64-encoded string.

In the IDE, from your mobile app that contains a Signature component:

1.  Capture a signature.
2.  From the Code **Code** tab, select **+** and add a **JavaScript query** to the screen.
3.  Add the following code snippet to the query, and replace `signature1` in the following example code with the name of your signature component.
    
    ```
    const base64String = await utils.getDataByObjectURL(signature1.value);return base64String;
    ```
    

4.  Click **+** to add a **Resource query** to the screen.
5.  Choose **Retool Storage** as the **Resource**.
6.  Select **Upload file** as the action type.
7.  Click the button next to the **File content** field and enter `{{ query1.data }}`. Replace `query1` with the name of your JavaScript query.
8.  Give the file a name, and click **Save**.
9.  Click **Run**.

The **Output** section of the query displays the Base64-encoded string that you uploaded to **Retool Storage**.

To verify that you've correctly captured the signature image:

1.  Navigate to the **Retool home** button and select **Resources** from the dropdown.
2.  Select **Retool Storage**.
3.  Find the signature file you uploaded to Retool Storage, and select **Download** from the Apps **Apps** menu.
4.  Open the downloaded file and copy the Base64 output.
5.  In the IDE, click the **Components** tab.
6.  Click **+** to add an Image component to the screen.
7.  In your mobile app, select the Image component to open the Inspector.
8.  Paste the Base64-encoded string into the **Image source** URL field.

The image displayed should look the same as the signature you captured.

### Upload a signature to an external data store

Queries that upload to data stores, such as Google Cloud Store and Amazon S3, require the correct MIME type and Base64-encoded data. Captured signatures use the `image/png` MIME type. You can use [utils.getDataByObjectURL()](/queries/reference/libraries/utils#utilsgetdatabyobjecturl) to convert blobs into a Base64-encoded string.

![Query to upload a signature](https://docs.retool.comhttps://docs.retool.com/assets/images/9adad4cd-3f86-4cd6-b4b3-09055220807f-4b4fa8800c91e53c15ef348e7a36c960.jpg)