# Getting started with embedded media

Learn how to use PDF, QR Code, and Video components to display embedded content.

Use embedded media components in your app to include content, via URL or upload, with which viewers can view and interact. Retool provides the following components:

-   [PDF](/apps/reference/components/pdf), which enables you to embed a PDF via URL, uploaded file, or JavaScript object.
-   [QR Code](/apps/reference/components/qr-code), which generates a QR code automatically based on a URL.
-   [Video](/apps/reference/components/video), which embeds a video from popular video services.

### PDF

[Demo](https://playground.docsdemos.retool.com/p/web/pdf)

### QR Code

[Demo](https://playground.docsdemos.retool.com/p/web/qrCode)

### Video

[Demo](https://playground.docsdemos.retool.com/p/web/video)

## Features

Key features of embedded media components include:

-   Add-ons to provide users with additional information about the component via tooltips and top bars.
-   Flexible content options for PDF components.
-   Event handlers triggered on click, and playback settings for Video components.
-   Customizeable styles.

## Specify content options

The **Content** section of the Inspector contains settings that control the content of the component. Use this section to define the source of your embedded content.

### PDF

Use one of the following **PDF source** options to identify your PDF:

-   **URL**: A publicly-accessible URL for your PDF.
-   **Storage**: A file that you can upload from your computer. Uploaded files are stored using [Retool Storage](/data-sources/quickstarts/retool-storage).
-   **JS**: A file object, usually the output of a query.

When using a URL, the PDF component could display a **PDF could not be loaded** error, and the browser console displays a [CORS](https://en.wikipedia.org/wiki/Cross-origin_resource_sharing) error. This usually occurs because your PDF is hosted on another server and doesn't have the [appropriate CORS headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS). There are several solutions to resolve this error:

-   Upload the file to Retool Storage and use the **Storage** option instead.
-   If you host the PDF, update the `Access-Control-Allow-Origin` header to include `https://<your-domain>.retool.com`.
-   Create a REST API query that retrieves the PDF URL. In the PDF component, set the **File URL** to `{{ query1.data.base64 }}`.

The **Add-ons** setting defines features that you can add to the component, like a tooltip.

The PDF component includes a **Top bar** add-on that is enabled by default. You can add a **Rotate button** and **Title** that are displayed alongside the page and download controls.

### QR Code

Enter the URL that you want your QR Code to represent in the **Value** setting. Retool automatically generates a QR code for you based on the URL.

The **Add-ons** setting defines features that you can add to the component, like a tooltip.

### Video

Enter the URL for your video in the **Video URL** setting. Retool supports popular video players, including YouTube and Vimeo, as well as direct links to video file types commonly supported by browsers.

To embed YouTube Shorts using the Video component, use the following URL format: `https://www.youtube.com/embed/{identifier_string}`, where `identifier_string` is the identifier at the end of the YouTube Shorts URL.

The **Add-ons** setting defines features that you can add to the component, like a tooltip.

## Configure user interaction

The PDF and QR Code components do not enable any user interaction.

Additionally, PDF does not support interactive elements, such as links or form filling. To retain PDF interactivity, consider using an [IFrame](/apps/reference/components/iframe) to embed the PDF directly from a URL.

The Video component includes an **Interaction** section in the Inspector, which contains settings that control user interaction. Use **[event handlers](/apps/guides/interaction-navigation/event-handlers)** to listen for and handle interactions with the Video component, including playing, pausing, loading, or ending the video.

Utilize the other settings—**Autoplay**, **Loop**, **Volume**, and **Playback rate**—to control the behavior of the video.

## Customize appearance

You can customize the presentation of your component in the **Spacing** and **Appearance** sections of the Inspector.

All components have a **Hidden** setting, which you can dynamically control with a truthy value that evaluates to `true` or `false`. You can also control the `hidden` property for a component using the `.setHidden()` method from event handlers and JavaScript queries.

You can also create custom style rules using the **Styles** setting. Each component has different styles that you can configure, but common ones include colors, fonts, and text styles. Use [app-level or organization-level themes](/apps/guides/presentation-styling/themes) to set these styles across all components.