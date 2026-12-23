---
title: Paywalls might be good, actually
email_summary: I won't be paywalling my site, but maybe more people should.
---

One of my [documented concerns](https://parmet.com/jeffrey/writing/ai-policy.html) was, as it always is these days, AI. I was centered on how I would use it: how it would impact my creative work, whether I wanted to use AI outside of my job, and so on. I won't rehash where I landed. Instead, I want to draw attention to what I thinking about less: how AI would use my site in turn.

I'm concious that my site has possibly been scraped 1000s of times by bots already, it's part of existing on the internet. Any site that can be scraped and consumed by Megaoligarchy AI Corp. Inc., LLC will be, and I've been pretty attentive to whether my site shows up in AI summaries (it does, though Gemini unsurprisingly prefers to cite my LinkedIn).

For people on the Internet who want to avoid [AI thievery](https://jskfellows.stanford.edu/theft-is-not-fair-use-474e11f0d063) or [retain site views](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) have a growing list of options:
- Tech which programatically changes your text to AI-illegible fonts via [clever use of ligatures](https://shieldfont.org/white-paper/).
- Disallowing via [robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro) (though the efficacy of that is... questionable).
- Requiring authentication to access content, such as paywalls and logins.

It's that last one which I've been turning over in my head, and not just because of the AI of it all. Many if not all of you reading this know I'm a regular listener to Gastropod, who recently published an episode about the effects of [AI on our food systems](https://gastropod.com/whats-ai-doing-to-our-food-a-tale-of-risky-recipes-fluctuating-grocery-prices-and-tinder-for-cows/). One of the aspects they covered was its impact on food blogs, which have suffered a huge hit in the age of AI summaries: the article I linked above re: site views showed that AI summaries cut website clicks by ~40%. A drop in clicks means a drop in site visits means a drop in ad revenue, which is the core of any free service on the internet. For all that ads suck, they're the only reason that we have free search engines (or anything free Google has ever made), that the internet supports blogs, or that we can all doomscroll til we drop.

Removing your content from AI training and summaries via the first two methods I listed (among others) is only one part of the problem: Google's AI Overview now has 2.5 billion [monthly active users](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/), which is a big number even if you assume many are accidental/incidental clicks. Gemini jumped from 400 million in 2025 to 900 million users in 2026. With so many people relying on AI to surface results, excluding yourself from [the emerging AEO market](https://www.optimizely.com/field-notes/articles/seo-vs-aeo) means you _will_ get fewer site visits and therefore less ad revenue.

So if the goal is to make a living by writing on the internet or working for a site that historically drives revenue through the site view -> ad pipeline, what can you do in the face of AI overviews and AI-driven searches?

AI companies aren't, as far as I was

One option is to adapt to the AI wave. The other option is the return of our least favorite internet safeguard: the paywall. They're not mutually exclusive! But you do have to be intentional to take advantage of both.

I'm not writing online to make money, so this analysis is driven by my curiosity. In a world where so much is motivated (directly or indirectly) by raw cash, the content we read changes shape to drive revenue. It's in our interest to understand how that's changing and what avenues exist to make an equitable internet for small and big creators alike.


## How are people riding the AEO/GEO wave without blocking AI?

### What are AI companies doing?

Most AI companies are not engaging on this issue: Google denies that AI is causing a decline in aggregate traffic to sites, even stating that AI Overviews send "higher-quality clicks" which lead to longer user engagement. That's despite a post on its own blog, which it quickly deleted, [showing the opposite](https://techcrunch.com/2026/12/21/google-blames-editorial-lapse-for-deleted-blog-post-on-ai-search-and-traffic-declines/).

And with the advent of ads in AI search, a push to have ad revenue shared with the content AI presents has largely been met with rejection: OpenAI has [no plans](https://pressgazette.co.uk/platforms/openai-not-planning-to-share-advertising-revenue-with-publishers/) to share ad revenue.

Perplexity, a medium-sized player, is the exception here. The company's AI-centered web browser [does split revenue](https://digiday.com/media/how-perplexity-new-revenue-model-works-according-to-its-head-of-publisher-partnerships/) from subscriptions and ads with participating publishers. Perplexity keeps 20% of all revenue, while the remaining 80% of what (at the time of publishing) comes out to be a $42.5 billion pool of revenue goes to participants based on three categories: direct visits from the browser, citations by the AI, and when content from a site is used to complete an AI-directed task.

### What are content publishers and site owners doing?

#### SEO, GEO, and AEO

One of the big terms in web traffic right now is AEO (or GEO). Historically there has been a huge industry around Search Engine Optimization (SEO), where professionals would spend their time optimizing a website's content to push it further up in search engines' (primarily Google's) result feed. Attaining Google page one in your niche set of keywords is a huge win, and it remains so (since AI uses SEO as part of its citation prioritization).

But SEO isn't enough anymore. The idea behind AEO (answer engine optimization) and GEO (generative engine optimization) is to affect how your content shows up in AI responses. This changes the focus from clicks to structured content with clear answers. The goal is to have AI cite the information more directly, which can lead to a higher proportion of citations and clicks but more importantly brand awareness.

Interestingly in my work the latter piece has created an interesting affect: while overall AI use to do political research is not that high, candidates have started beefing up their stated policy positions on their websites so that voters interested in particular issues can get direct results. 

#### Collective licensing marketplaces

Some organizations, such as The New York Times, have signed licensing deals with major AI corporations for access to their content as part of copyright lawsuit settlements. These deals pay from the scrapers to the scrapees. Though the payment is probably not substantial, any money is better than no money, I guess.

Small- and mid-sized sites have started emulating this behavior through coalitions like the [Internet Licensing Collective](https://internetcollective.org/), which offers AI companies a place to legally license billions of works and pays their participants per-use. This has achieved broad adoption: AP, The Atlantic, Reddit, Time, and even WebMD are members.

#### Pay-per-crawl

Similar to collective licensing, major infrastructure developers such as Cloudflare have [rolled out tools](https://blog.cloudflare.com/introducing-pay-per-crawl/) which let their users block AI crawlers or charge them a fee to access data.

The usual setup here is that some summary information is available for free while deeper content is locked behind pay-per-crawl or other AI blocks.

#### Driving owned audiences

An "owned audience" is a group that you (as a publisher) have direct access to through notification channels not owned by search. For anyone who got an email when I posted this, you are part of my owned audience! :)

This provides a more consistent form of readership and site views, which helps stabilize revenue from ads.

## Paywalls?

All of these ideas exist on a spectrum, from most available (and therefore most vulnereable) to most gated (and therefore least user-friendly). On the far end of the spectrum is the paywall, which promises an ad-free experience in exchanged for some form of payment.

The first major media paywall launched in 1995, by the [Wall Street Journal](https://thehistoryoftheweb.com/its-time-to-pay-the-meter/). Various other sites added limited paid content, but for the first ~20 years of the world wide web, paid content was the exception. As the internet developed, it became more common to meter free access: you get X free articles per period, and then you have to subscribe to see more.

This model was largely used by print media who migrated to digital, though in the last 15 years it's become far more common for other media sites.

Let's consider the revenue model for a second to get us all on the same page. This is all a combination of two numbers: the volume of site visits and the amount of money per site visit. In ad jargon these are called impressions and "cost per mille," respectively. Cost per mille is how much you're paid (or are paying, if you're buying an ad) per 1,000 impressions. If you're curious about this let me know and I'll get into it.
- In a free model, you get many impressions and are usually paid a small CPM (say, $1-$40 depending on how in-demand your ad spots are).
- In a paywalled model you get fewer impressions, but each one pays a sizable subscription fee.

So in a world where you're getting far fewer impression because of AI search, it suddenly looks much more viable to move towards a paywalled model, if not to adopt it outright. Especially if you're good at moving a free page view to an owned model, you can create a healthier revenue stream which consists of a far more dedicated audience.

There's some evidence that, while paywalls drive away the vast majority of potential readers, they are effective at driving revenue:
- [A study found](https://news.nd.edu/news/subscription-required-newspaper-paywalls-scatter-most-readers-but-provide-surprising-value/) that when readers encounter a paywall, they are 84x more likely to subscribe to a site than those who do not encounter one.
- Though a [Pew study](https://www.pewresearch.org/short-reads/2025/06/24/few-americans-pay-for-news-when-they-encounter-paywalls/) found that only 1% of users pay for access to a site when they hit a paywall, 17% of US adults pay for news (and that fraction rises among older, more Democratic, and more highly-educated audiences). Not to mention that the 1% case could still drive more revenue than a completely free model.

## Ok, that's a lot of words

Three of the avenues I researched to write this piece stuck out to me: Perplexity's revenue share model, pay-per-crawl, and collective licensing. Each of these three feels like a pretty elegant solution, and they can all work together as levers to balance AI access and revenue needs.

But as it stands, I've softened my theoretical dislike of paywalls a bit. Making money on the internet is absurdly hard work, and low-effort content is often rewarded just as much or more than high-effort content. I won't begrudge somebody who's built a strong, dedicated audience from paywalling. Doesn't mean I'll pay, though!

P.S. check out [this article](https://www.researchgate.net/publication/404264856_Science_Behind_a_Paywall_Restricted_Access_Limits_the_Promise_of_Artificial_Intelligence) which argues that AI should get __more__ access to literature. Food for thought, for sure.