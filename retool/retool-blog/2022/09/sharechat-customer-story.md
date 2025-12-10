*This blog post was published on September 21, 2022.*

# How India's largest social media app builds internal tools to operate faster


[ShareChat](https://sharechat.com/) is India’s largest native social media app with over 300M monthly active users and over 15 Indian languages supported. To keep up with rapid growth, the team at ShareChat developed scrappy internal tools to support their most critical needs.


However, scrappiness came with a few costs: suboptimal user experiences and a lot of time spent on maintenance. The gaps created friction for ease of use. And as more tools were built with different frameworks and libraries, they were difficult to maintain and update over time. All of these problems contributed to inefficiencies in engineering and operating speeds at ShareChat.


[Akshat Bhargava](https://www.linkedin.com/in/akshat22/) joined ShareChat as a product manager to fix these internal tooling problems. He had three priorities for his team: build internal tools fast without sacrificing quality, create more productive user experiences, and reduce maintenance needs for the long term.


Very quickly, the new approach took off. Teams from operations to content moderation adopted the new internal tools framework. **This is the story of how Akshat and the Tools Team created a more efficient process for building internal tools at ShareChat. The end result: ShareChat builds tools and operates faster, all while reducing engineering expenses by 20%.**


## Creating a new process for building internal tools


## Creating a new process for building internal tools


Before Akshat joined, product teams and operations teams all built their own fullstack internal tools (owning both the frontends and backends). But as the company grew and required more custom apps, they knew that they needed to evolve the process.


“Most of the code that was written for internal tools was about shipping things as fast as possible,” says Akshat. “Speed is important, but with traditional development, faster often means that you deprioritize the user experience.”


## A new internal tools process (V1)


## A new internal tools process (V1)


Akshat and his team established a Tools Team to own and develop the frontends for all internal tools, while other teams continued to own their backends. The Tools Team wanted to maintain a consistent and high-quality user experience across all internal tools without being a bottleneck on the way teams use their data—as teams needed to make frequent changes to their backends.


“At fast-growing startups, I don’t recommend that one team owns the backend,” says Akshat. “You typically see this model at larger companies since it optimizes for stability. But startups can’t afford to have 6 to 12-month development cycles. We launch entire new product lines in a matter of weeks or months. That’s why we decided to split ownership between the frontend and backend.”


But the next big problem for ShareChat: how would the Tools Team build frontends fast enough to meet the demand?


## Democratizing app development


## Democratizing app development


The latest iteration worked at ShareChat for 6 months. But it started breaking down as more requests for frontends added to a bottleneck on the Tools Team.


Even after prioritizing tooling requests, the Tools Team couldn’t code and maintain all custom frontends that met high standards for user experiences. And hiring more engineers would be too expensive and slow.


## A   new internal tools process (V2)


## A   new internal tools process (V2)


The only way to scale and meet demand was to enable end-teams to build frontends—reverting to a model similar to their original process—but this time equipping teams with a platform, frameworks and structure so that development could be fast and apps could scale as the company grew.


“We wanted to build tools for all of the use cases that teams needed,” says Akshat. “But we couldn’t keep up with demand. So we looked into democratizing app development. We wanted to enable teams to build their app frontends using the frameworks that we provided.”

End teams can now build apps faster by using Retool as their frontend builder (V2) on top of their production data sources. The Tools Team provides the frameworks and structure to help.

Akshat evaluated Retool, Google AppSheet, and Zoho Creator to help provide the platform needed. During his evaluation, he noticed that Google Appsheet and Zoho Creator would only solve simple use cases, like building forms and tables. But his team needed to build complex tools that could last.


Akshat and team scheduled a [demo](https://retool.com/demo/) with Retool to learn more. Technical product managers at ShareChat built a proof of concept app in Retool that added value immediately—and they enjoyed using it.


“Since we wanted to avoid the overhead for our team, we needed the platform to be intuitive and easy to use,” says Akshat. “Retool met those requirements. We noticed good adoption signals and feedback from our proof of concepts, so we decided to use Retool as our platform for building internal tools across the company.”


## Onboarding creators 20% faster with Retool


## Onboarding creators 20% faster with Retool


The operations team needed to verify and onboard thousands of creators to help grow the content side of their business. They knew enough SQL to iterate on and build a Creator Ops Management app using Retool.


The Creator Ops Management app needed to:


- Help operations managers identify creators, understand their backgrounds, look at their ShareChat content, update engagement scores, and accept or reject the user for creator programs
- Integrate with existing databases and APIs to populate creator information, as well as write back to keep data up-to-date
- Integrate with calling software and the WhatsApp API so that ops folks could communicate directly with creators
- Offer the safety and security needed for deploying apps at scale, such as SSO, audit logs, access controls, and git-based source control


The Creator Ops Management app was built and deployed 10x faster than originally expected with Retool—within 9 days. Akshat estimates that it would have taken them over 3 months to build and deploy this app using the previous model. Retool enabled the operations team to build a custom app optimized for their use case, and saved Tools Team engineers time to work on their biggest opportunities.


Now, the operations team successfully onboards all creators faster in one Retool app that’s connected to their chosen data sources. More than 50 people use the Creator Ops Management app to onboard over 50,000 creators every month. Akshat mentions that the operations team is 20% faster at onboarding creators than before, and they’ve been able to scale the team more efficiently.

The operations team build and uses many Retool apps to be more productive. The app above helps them to quickly add and update in-app banners targeted to cohorts of creators.

## Promoting productivity across the company


## Promoting productivity across the company


ShareChat now builds best-in-class internal tools and operates much faster. End-teams can build tools themselves in Retool, saving time for Tools Team engineers to work on bigger priorities, like building the most complex internal tools (which require legacy inputs) and modernizing their infrastructure (moving from monolithic to microservices architecture which is a longer-term project for the team).


“With Retool, we’ve drastically increased our productivity to build internal tools for both mission-critical and pilot use cases,” says Akshat. “It gives teams the power to build tools themselves using the controls that we provide.”


ShareChat has built more than 500 Retool apps and has over 900 monthly active users. Along with the Creator Ops Management app, the team shared 2 other popular apps:


- **Chatroom Content Moderation app**: The moderation team built and uses a Retool app to provide and revoke user access to moderate chatroom content.
- **Events Coordination app**: The community team creates events, notifies stakeholders, updates milestones, and tracks event tasks. It helps the team create higher quality events faster to improve user and creator experiences.


Over time, ShareChat has evolved the way everyone builds tools and operates internally. To get there, Akshat recommends creating a culture where teams can build apps to solve their own use cases. For example, the Tools Team reminds folks about what they can build through an internal video series. The videos teach ShareChat teams how to write efficient queries, integrate the ShareChat API, and optimize their apps in Retool. They also put up “Did you know” posters around the office to encourage app building. They display messages like, “Did you know you can integrate Slack with Retool apps.”


## Reducing engineering costs by 20%


## Reducing engineering costs by 20%


As an added benefit from using Retool, ShareChat is able to build more tools with less engineering resources. Akshat says, “Building tools for all of our use cases would have required a much bigger engineering team. We’ve reduced our engineering expenses by 20% while still building out those critical use cases with Retool.”


By using the Retool platform, teams at ShareChat can build any internal tool they need to hit their goals faster.


> “We encourage teams to build apps that solve more use cases in Retool,” says Akshat. “We’ve already more than doubled developer throughput without adding more resources, and we’re just getting started.”
