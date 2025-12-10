# Offline assets

Create assets that can be viewed offline with Retool Mobile.

The **Offline Assets** app setting in Retool Mobile allows you to store PDF files that can be retrieved and viewed offline, or in situations where internet connectivity is limited.

## Create a new offline asset

PDF is currently the only file type supported for offline assets.

To create a new offline asset, upload a PDF URL to your mobile app from **App settings > Offline Assets**.

1.  Click the **App settings** (gear icon).
2.  Select **Offline Assets**.
3.  Click the **Add new** button.
4.  Populate the **Name** and **URL** of the PDF.
5.  Click **Add**.

## View an offline asset with PDF Viewer

To view your PDF with the PDF Viewer component, your URL must have a policy that allows retool.com to access the PDF file. CORS policies vary between cloud and self-hosted (for example, `https:{domain}.retool.com` for cloud-hosted organizations, and `FQDN` for self-hosted organizations). To view an example CORS policy, refer to [Configure the CORS policy](/data-sources/guides/connect/amazon-s3#configure-the-cors-policy).

You can also upload a PDF as a [Retool Storage](/data-sources/quickstarts/retool-storage) resource, and select **Copy URL** from the `...` dropdown menu.

To use the PDF Viewer component:

1.  Open the **Component tree** panel.
2.  Select the **+** to add a new component.
3.  Select the PDF Viewer component and drag it to the App IDE.
4.  In the **Inspector**, select **Offline Asset** from the **PDF source** dropdown.
5.  Select the **Offline Asset** to view from the dropdown list.

The PDF Viewer component displays the selected offline asset.