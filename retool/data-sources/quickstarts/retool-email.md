# Retool Email quickstart

Learn about the fundamentals of Retool Email.

Retool Email is a hosted email resource for cloud-hosted organizations to send emails without needing to configure an email provider.

## Features

With Retool Email, you can:

-   Send emails from apps and workflows using queries.
-   Write messages using plain text, HTML, or Markdown.
-   Include attachments with sent messages.
-   Set a **Reply-To** address and add **CC/Bcc** recipients.

## Availability and limits

Cloud-hosted organizations on paid plans can send up to 120 emails per hour. Organizations on the **Free** plan can send up to 50 emails per day.

## Customization

Retool does not allow users to modify the sender email address. However, you can set a **Reply-To** address so that replies are sent to the email of the your choice.

Retool sends emails from one of the following addresses:

-   `mail@<your-org-domain>.retool-email.com` when a **Reply-To** address is set.
-   `noreply@<your-org-domain>.retool-email.com` when no **Reply-To** address is set.

Messages from Retool Email always include a `Sent via Retool Email (https://retool.com)` line at the bottom. If it is critical to remove this line of branding, Retool recommends using an [SMTP server](/data-sources/guides/connect/smtp).