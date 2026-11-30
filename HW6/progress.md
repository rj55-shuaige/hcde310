# HW6 – Snow Compare Progress

A user can select two ski resorts, compare their live weather forecasts and observed snowpack conditions, and save the comparison for future use.

## 1. Flow Diagram

The following diagram illustrates the main user flow, including user input, API requests, data processing, JSON persistence, and the results displayed in the interface.

![Snow Compare Flow Diagram](evidence/Flow-diagram.png)

## 2. What Works Now

Our Flask application currently supports two Washington ski resorts: **Crystal Mountain** and **Stevens Pass**. Users can select two different resorts and compare their weather forecasts and observed snowpack conditions.

We use two external APIs:

- **Open-Meteo API:** Provides forecast snowfall, snow depth, average temperature, and maximum wind speed.
- **NRCS SNOTEL API:** Provides observed snow depth, snow water equivalent (SWE), and observation dates.

The application retrieves live data from both APIs, processes the responses, converts measurement units, and displays the comparison results in the web interface.

Users can also save comparisons to a JSON file (`data/saved_comparisons.json`) and access their saved comparisons later. The application loads saved records when the home page is opened and prevents duplicate comparisons, including when the order of the two resorts is reversed.

The application also handles invalid resort selections, API request failures, and unavailable forecast data by displaying appropriate messages to users. Missing JSON files are handled by initializing an empty list.

We have tested the main comparison flow, API connections, JSON saving, duplicate prevention, and data persistence after restarting the application.

### Demo Video

The following recording demonstrates the main Snow Compare user flow.

<video controls width="100%" src="evidence/screen_recording.mp4"></video>

[Watch the Snow Compare demo video](evidence/screen_recording.mp4)

### Screenshots

**1. Flask Application**

The Flask application running with the resort selection interface.

![Flask Application](evidence/flask_application_test.png)

**2. Live Comparison Results**

The comparison results displayed for the selected ski resorts.

![Snow Compare Results](evidence/snow_compare_results.png)

**3. Saved Comparisons**

The saved comparison records displayed in the application.

![Saved Comparisons](evidence/saved_comparisons.png)

Additional API and error-handling test screenshots are available in the `evidence/` folder.

## 3. What's Left for P3

### High Priority

1. Add the remaining four ski resorts and verify their coordinates and corresponding SNOTEL stations.
2. Verify weather and snowpack data accuracy, measurement units, and observation timestamps.
3. Improve error and empty-data handling, especially when SNOTEL observations are unavailable or only partial API data is returned.
4. Complete at least four meaningful checks and at least two automated `pytest` tests, including at least one failure-case test.
5. Conduct usability testing with at least three people from our target audience and collect feedback.
6. Make at least one improvement based on user testing and document the findings in `testing.md`.
7. Ensure that another person can run the application using the README, `requirements.txt`, and `.env.example`.

### Medium Priority

1. Improve the comparison layout and visual hierarchy to make differences between resorts easier to understand.
2. Improve the saved-comparison experience and provide clearer feedback when a comparison has already been saved.
3. Add explanations for technical terms such as SWE and clarify the units of each measurement.

### Low Priority

1. Refine the overall visual design, spacing, and styling.
2. Add more context to help users interpret differences between forecast snowfall and observed snowpack conditions.

## 4. Design Decision

We decided to prevent users from saving duplicate comparisons. For example, Crystal Mountain vs. Stevens Pass and Stevens Pass vs. Crystal Mountain are treated as the same comparison.

We implemented this functionality using the `is_comparison_saved()` helper function. It converts the two resort IDs into a Python set and checks whether the same pair already exists in the saved comparisons.

If the comparison has already been saved, the application displays a message instead of creating another record.

We made this decision to prevent duplicate records and keep the saved-comparison list organized and easy to use.

## 5. P3 User Testing Plan

Our target users are skiers and snowboarders who visit ski resorts in Washington. We plan to recruit three participants with different skiing experience levels.

| Participant | Experience Level | Proposed Testing Date |
| --- | --- | --- |
| Chloe Zhang | Beginner | December 2, 2026 |
| Zemar Chen | Intermediate | December 3, 2026 |
| Aaron Lin | Advanced | December 4, 2026 |

### Testing Task

Imagine you are planning a ski trip for tomorrow. Use Snow Compare to compare two ski resorts, decide which one you would prefer to visit, and save the comparison for future use.

### What We Want to Learn

- Can users complete a comparison without help?
- Can users understand the weather and snowpack information and its measurement units?
- Can users make a decision based on the information provided?
- Can users save and reopen a comparison?
- Do users understand the messages displayed when data is unavailable or an error occurs?

After the testing sessions, we will document the findings in `testing.md`, identify the most important usability issues, and make at least one improvement based on participant feedback before the final P3 submission.