# Reference dates and times in components

Learn how to reference dates and times in various components.

You can reference a configured date and time in various components, preserving the user's selected time zone.

## Use dates and times in tables and other components

You can manage time zones for date and time values in the [Table](https://retool.com/components/table) component: set the **Column Type** to **Time** or **Datetime**. You can also use the same **Manage time zone** options in other components that support date and time values.

![Date Time column with mapped value moment formatting](https://docs.retool.comhttps://docs.retool.com/assets/images/811951bf71bd817d8ddf53099f9bfcdb-1800-9ff366405e3ab359b22c636a1e8ae808.jpg)

If you use date and time values elsewhere, such as a [Text](https://retool.com/components/text) component or in a notification, you can [write JavaScript](/queries/quickstart) using the pre-loaded [Moment](https://momentjs.com/) library to format time zone differences. For example, you can convert and display a timestamp using the current user's local time:

```
{  {    moment(self.value).tz("local").format("YYYY-MM-DD hh:mma z (Z)");  }}
```

In this example, a value of `2022-09-01T15:00:00.000Z` (15:00 UTC) would appear to a user in New York (Eastern Time) as `2022-09-01 11:00am (-5:00)`.

You can also use this formatting for the **Mapped value** on a **Table** column:

![Text column with mapped value moment formatting](https://docs.retool.comhttps://docs.retool.com/assets/images/c92970b136dcce6a58dddf267afa3b72-1800-473e41b5d9281a2526776685d1435c10.jpg)