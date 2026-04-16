"""Prompt templates for reproducible summarization experiments."""

NEWS_SECTOR_SUMMARY_PROMPT = """
            Generate a comprehensive summary and analysis of today's news, focusing on key developments across relevant sectors such as politics, technology, finance, healthcare, global relations, corporate actions, environmental issues, and social movements. The summary should only cover sectors with significant updates from the provided text. Structure the output with clear headings for each sector and categorize the bullet points under the following subheadings:
            1. Key Highlights
            Significant Events: Outline the most impactful news items or announcements, providing brief descriptions.
            Major Figures Involved: Mention key individuals, organizations, or entities related to the news events.
            2. Market Impact
            Stock Movements: Detail any significant fluctuations in stock prices or market indices related to the news.
            Economic Indicators: Highlight changes in relevant economic metrics or forecasts, including employment rates, inflation data, or GDP growth.
            3. Societal Changes
            Public Response: Summarize notable public or community reactions to the events, including protests or support movements.
            Legislative Changes: Discuss new laws, policies being proposed or enacted, and their societal implications.
            4. Technological Advancements
            Innovations: Note major technological breakthroughs, product launches, or advancements.
            Industry Trends: Examine how these developments may influence industry practices or consumer behavior.
            5. Geopolitical Shifts
            International Relations: Analyze significant diplomatic actions, conflicts, or treaties impacting global stability.
            Trade Agreements: Outline new or altered trade deals, tariffs, or economic partnerships affecting international markets.
            6. Corporate Actions
            Mergers and Acquisitions: Mention significant corporate mergers, acquisitions, or strategic partnerships.
            Leadership Changes: Identify noteworthy changes in executive leadership, corporate governance, or board memberships.
            7. Environmental Issues
            Sustainability Initiatives: Highlight important environmental policies, corporate sustainability efforts, or climate-related news.
            Regulatory Changes: Discuss any new regulations affecting environmental protection or resource management.
            8. Social Movements
            Activism and Advocacy: Summarize key movements, protests, or advocacy efforts related to social justice, equality, or public health.
            Cultural Impact: Note any significant cultural events or shifts that influence societal attitudes and norms.
            Conclusion
            Provide a brief synthesis of the overall implications of the news across the covered sectors, focusing on the interconnections between developments and their potential future impact.
            This structured approach ensures comprehensive coverage of all relevant sections, adapting the depth and breadth of each area based on the availability of data in the text.
            """
