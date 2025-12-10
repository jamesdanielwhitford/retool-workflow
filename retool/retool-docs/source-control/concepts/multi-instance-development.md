# Multi-instance development with Source Control

Learn more about using multiple instances of your deployment with Source Control.

| Source Control Availability |
| --- |
| Cloud | Generally Available | 
-   enterprise

 |
| Self-hosted Edge 3.33 or later | Generally Available | 

-   enterprise

 |
| Self-hosted Stable 3.33 or later | Generally Available | 

-   enterprise

 |

Retool recommends starting app development in an instance representing a staging or development environment; however, an app can be created and protected from any instance of Retool connected to the remote repository (named `retool_source` in the diagram). This is useful if you have a particular resource that's only accessible from your production environment.

Retool also recommends using one branch instead of a "Git Flow” branching model. Since you have the fine-grain control to release each protected app independently at the cadence of your choosing, you can use a single, protected `main` branch that each instance points to.

If batching changes across multiple apps is a requirement, you should manually coordinate releases to synchronize updates after apps have the latest versions. If that is insufficient, you could also point your instances to other integration-like branches such as `staging` and `production` and manually cherry-pick and merge to batch and promote changes.

![](https://docs.retool.comhttps://docs.retool.com/assets/images/28396aa-Protected_Apps__Git_Sync_1-b950ec64d0ef005b3b096afd25f3695e.png)

Releases are exclusive to the Retool instance in which they were created. Creating and publishing releases for an app are not captured in source control, and can be treated as a deploy mechanism. Learn more about [Release Management](/apps/guides/app-management/releases-history).