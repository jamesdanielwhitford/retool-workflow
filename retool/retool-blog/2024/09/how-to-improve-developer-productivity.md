*This blog post was published on September 17, 2024.*

# How to improve developer productivity


Gathering productivity data is tricky, but acting on it can be even harder.


In the first part of this series, [we explored ways to measure developer productivity quantitatively and qualitatively](https://retool.com/blog/how-to-measure-developer-productivity). That data should have given you some ideas about where to start looking for bottlenecks, but it’s one piece of the puzzle.


Improving productivity starts with getting to know not just where, but *how* your team is being slowed down. “One of the worst things you could do is try to implement new processes to move faster, without identifying the underlying problems or bottlenecks,” says Emily Field, engineering manager at Retool. The first step is to understand how engineering work is (or isn’t) happening first, without trying to change it.


## Identify your blockers


## Identify your blockers


You’re looking for signal on what work is harder than it needs to be, what takes longer than it should, and if there are tasks that can be automated or eliminated altogether.


In the first part of this guide, we identified how to measure developer productivity in ways that are *actually* useful, which can surface inefficiencies in your engineering org. Here are a few more ways to uncover bottlenecks:


- **1:1s**: Meetings with your reports are a natural opportunity to take a temperature check on how pressured people are feeling and where they’re getting stuck.
- **Surveys**: You can gather more consistent sentiment data to compare by surveying team members. Consider asking team members to identify tasks that take longer than expected, or processes that involve a lot of manual steps.
- **Job shadowing**: “[The best way to find out how broken a system design is is to try to use it exactly as designed](https://www.reddit.com/r/programming/comments/13mieqj/comment/jkvwzvf/).” Consider immersing yourself in a sprint cycle.
- **Retrospectives**: “[Don’t just retro incidents, retro your successes too to understand how they unfolded… when you do that you can know how and when to recreate them.](https://youtu.be/Yj7ZYuT1LFY?si=E-xjxghgsyBnzDXy&t=780)”


## Typical threats to productivity


## Typical threats to productivity


When you’re equipped with data and have hopefully identified some potential bottlenecks, you should start to see some themes emerge. While every organization’s challenges will be different, there are patterns to the types of problems you’ll see, and potential fixes.


**1. Undifferentiated heavy lifting**


[Jeff Bezos coined the term undifferentiated heavy lifting](https://youtu.be/i88o_0IHTqA?si=kV9IopDbHCcs3zX5) (UHL) to refer to the type of work that is essential to software development and deployment, but is effectively the “price of admission” rather than work that actively advances your ideas towards building a product or feature. This could be anything from provisioning servers and managing load balancers or data centers to building internal tools—work which you can consider standardizing, automating, outsourcing, or [solving with tooling so your engineers can focus on efforts that only your company can do](https://retool.com/blog/how-doorstead-doubled-developer-velocity-with-retool). As your company grows, you may hire in-house experts who could theoretically handle these tasks, but it’s still important to consider the best use of their time and expertise.


**2. Toil**


Toil is tedious, tiresome work that does not solve novel problems and hinders moving your business forward. While the term [originates from Google](https://cloud.google.com/blog/products/management-tools/identifying-and-tracking-toil-using-sre-principles) in relation to Site Reliability Engineering, examples of toil are found throughout the software development lifecycle: any time-consuming or repetitive tasks that have no enduring value and could be automated or solved with tooling. Toil is not only a time waster, it can also lead to resentment and burnout in team members whose roles involve too much of it. While you could outsource these tasks, it’s often more efficient to identify ways to standardize on and reuse solutions so you can eliminate it altogether.


Most scaling companies will eventually face this conundrum: Toil can often be eliminated with internal tools, but [building those tools is toilsome](https://retool.com/customers/snowflake). Tasks like building a UI from scratch are time consuming without addressing the underlying business needs.


**3. Technical blockers**


Even if your team is working exclusively on truly differentiated business efforts, they can still be slowed down by technical bottlenecks, such as a slow CI system (often a challenge as you scale) or poorly designed architecture with tightly coupled components. A lack of investment in monitoring and observability can lead to a disproportionate amount of time spent on root cause analysis debugging (affecting that MTTR score for those tracking DORA metrics).


## Cultural blockers


## Cultural blockers


**1. Moving too quickly**


Small startups with fewer people are usually more nimble, quick to adopt new technology, and free of processes that can slow you down. As you scale up though, the downside emerges: without existing processes (or documentation of those processes), people can inadvertently spend a lot of time reinventing the wheel. It’s harder to borrow from other team members’ work when no one is documenting what tools they’re using, dependencies they’ve identified, or tests they’ve written. This can result in a lot of wasted engineering time, and over time, the effects of cutting corners or duplicating work can snowball to the point where your application or service is unreliable. It’s rare for small startups to prioritize or incentivize things like documentation, but it is possible. You can even leverage technical solutions for cultural problems:


> “When Retool was really small, we wanted to make sure that all of our engineers wrote thoughtful messages for our user-facing changelog, so that all the little bugs and requests were being featured. So we made that a blocking step in our CI: you had to write a good changelog message which would pipe to the Retool app and Retool would review it. We could have relied on senior engineers to enforce this, but for tasks that don’t require human discretion, it’s valuable to lean into automated checks so that the team can be really thoughtful about the things that do.” — Emily Field, Engineering Manager at Retool


**2. Moving too slowly**


At the other end of the spectrum, once your company reaches a certain scale, with enough customers complaining when your offering is unstable, you start introducing process, compliance requirements, and coordination among groups. Suddenly, it’s hard to run fast because someone on a different team has to sign off on your project before it can move forward, and they have their own targets and SLAs to meet. This rigidity isn’t inherently bad (checks and balances exist for good reason), but it is well known that within big companies, small teams tasked with special projects are suddenly, mysteriously able to pull rabbits out of hats when they’re freed up from the usual processes. [If your company has multiple “North Star” metrics](https://opencoreventures.com/blog/2023-06-05-artificially-constrain-one-goal-to-create-creativity-velocity/) and each group is optimizing for something different, it’s worth seeking alignment from senior leadership on the one, paramount goal that everyone should be rallying around—that clarity makes it easier to get unblocked when one team’s process is hindering another’s.


**3. Meetings and interviews are eating into focus time**


“Currently, my workday looks like this:


- Wake-up, check status of services
- Daily
- Get something to eat
- Meeting
- Might as well get a coffee
- Meeting
- Might as well eat again
- Meeting
- Let’s get another coffee
- Start working
- ‘Hey’
- 30 minutes later time for another coffee
- Meeting
- Eh, not worth it to start now”


			— [r/programming](https://www.reddit.com/r/programming/comments/1bbcoec/comment/ku9rq8q/)


Meetings have always threatened focused work, but with the growth in remote meetings—[Harvard Business Review’s research](https://hbr.org/2022/12/no-remote-employees-arent-becoming-less-engaged) found that there were 60% more remote meetings per employee in 2022 compared to 2020—getting into flow state is proving ever more elusive for engineers. Tracking uninterrupted work hours vs meeting hours should be revealing here. You don’t have to go so far as to declare meeting bankruptcy and [cancel all recurring group meetings](https://www.bloomberg.com/news/articles/2023-01-03/shopify-ceo-tobi-lutke-tells-employees-to-just-say-no-to-meetings), but you can get them under control:


- Ensure every meeting has a pre-existing agenda, with templates for different types of meetings.
- Make meetings opt-in. People can join to get unblocked, but otherwise aren’t required to come.
- Make status updates, stand-ups, and candidate assessments asynchronous.
- Analyze your interview process and cut interviews with the least impact on ultimate hiring decisions.


## How to make realistic productivity improvements


## How to make realistic productivity improvements


## Don’t rip and replace (yet)


## Don’t rip and replace (yet)


It can be tempting to start from zero when looking to make productivity gains. “A classic mistake engineering leaders make is ripping out whatever infrastructure or dev environment you have instead of investing in it,” says Emily. “The technology you already have is probably good enough. The problem is probably how you’re using it.” This goes back to trying to understand the root of your bottlenecks before making sweeping changes—often there is a lot to salvage from your current systems once you identify and eliminate the blockers.


## Slow is smooth, smooth is fast


## Slow is smooth, smooth is fast


An investment of an extra 45 minutes to write tests can save a lot of time compared to constantly having to redo a build. Ensuring you have a robust feature management system in place to enable safe, reliable rollbacks creates both psychological and literal safety when deploying to production. Setting your team up with the right tooling so they don’t have to build undifferentiated solutions from scratch. These are examples of moving slowly at first to enable going fast later. As an engineering manager you are in a position to zoom out and see where those edges can be smoothed out, and introduce those optimizations on behalf of the entire team.


## No universal solutions


## No universal solutions


“It depends” is the favored response of senior engineers when presented with questions or proposals, and choosing the right levers to boost productivity is no different. What works for one type of bottleneck at a certain scale will not be effective for others.


Onboarding to a large codebase is a common challenge for engineers. It’s time consuming and tedious. You could solve this a few different ways:


- Mandatory show-and-tell sessions
- Enforcing and rewarding thorough documentation
- Implementing tooling to infer relationships in the codebase and generate a summary


Which solution works for your organization will depend on your company’s size, priorities, resources, and whether your team is collocated or distributed.


## Getting your team's buy-in


## Getting your team's buy-in


Getting everyone on board with changes starts with including your team in the process. By now, hopefully you’ve already included their input when you were identifying blockers and potential solutions. The next steps:


- Seek feedback on your solution from your team or a smaller review panel, including a mix of engineers of different levels and tenure.
- Get them to stress-test your proposed changes for unintended side effects. That could mean running a pilot project with a new tool (see ‘Start small’ below) or testing one sprint cycle with a focus on prioritizing code review.
- Work together to iron out the wrinkles—this can help people to feel more invested in the outcome.


## Start small


## Start small


If you’re adopting new technology, a well–scoped, successful pilot project can help you gain traction by word of mouth as engineers begin to see the tangible results from one initial use case. At Retool, we’ve seen this time and again as customers trial the platform for building one internal tool, with adoption growing as other teams learn about it. Hearing about how something worked from a peer is always going to carry more weight than being told to use a tool (or process, or system) by leadership.


## Communicating change


## Communicating change


Transparency is a strong antidote to skepticism. Documenting not only the solution but *how you arrived at it* is critical. Giving your team this context in written format can help build trust and give the team time to absorb the information on their own. Follow up with a synchronous meeting (multiple, if you’re distributed across time zones) so people have an opportunity to ask questions. You may want to bring in your review panel or team members who took part in a pilot to share their experiences firsthand.


## Lastly: Always be iterating


## Lastly: Always be iterating


Even with great success, it’s important not to get too attached to your solutions. Your company might not be actively scaling, but other changing factors could impact your team’s productivity. Be prepared to reevaluate frequently. “On my team we change the meeting structure probably every quarter to accommodate new team growth, new goals, and new priorities,” says Emily. “Everyone knows they are owners of these processes, so if something isn’t working they should speak up—let’s change them.”


Ready to unblock your team? See how Retool customers are saving engineering time and shipping internal tools without the heavy lifting, [book a demo](https://retool.com/demo) to give it a whirl, or [start for free today](https://login.retool.com/).
