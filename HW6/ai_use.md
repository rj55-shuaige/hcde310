# AI Use Log — HW6

This document records how AI tools were used during the implementation and documentation of Snow Compare in HW6. AI was used as a supporting tool for implementation assistance, debugging, reviewing requirements, and organizing documentation. We remained responsible for the final implementation, testing, and project decisions.

---

## Member A — Product & Documentation (Murphy Jiang)

### 1. AI Use Overview

**AI tools used:** Claude

**Purpose of AI use:**

I used AI as a supporting tool to review the HW6 assignment requirements and organize the project documentation. My AI-assisted tasks included:

- Reviewing the HW6 rubric to identify required deliverables and documentation.
- Checking whether our progress documentation covered the required implementation evidence, testing plan, and prioritized tasks.
- Reviewing the consistency between our planned user flow and the implemented application.
- Improving the clarity of documentation and descriptions.
- Identifying potential gaps in our testing and documentation.

AI was used to help review and organize our existing work. The project decisions and final documentation were reviewed by our team.

### 2. Specification Before Prompting

**Task 1: HW6 Requirements Review**

- **Task:** Review the HW6 assignment requirements and identify missing deliverables.
- **Expected behavior:** Identify the required files, evidence, testing documentation, and submission requirements.
- **Constraints:** Follow the assignment rubric and avoid adding unnecessary features beyond the MVP.

**Checks:**
1. Check that all required HW6 deliverables are accounted for.
2. Check that the documentation describes the implemented application rather than only planned features.
3. Prioritize missing deliverables based on the assignment rubric.

**Task 2: Progress Documentation Review**

- **Task:** Review our progress documentation for clarity and completeness.
- **Expected behavior:** Identify missing implementation evidence, testing details, or inconsistencies.
- **Constraints:** Preserve our actual implementation decisions and avoid claiming functionality that has not been tested.

**Checks:**
1. Check that the documented user flow matches the implemented application.
2. Check that the test plan covers the main flow and relevant error cases.
3. Check that implementation evidence is clearly referenced.

### 3. AI Prompts and Generated Output

**Prompts and full transcripts:**

[Paste Murphy's complete AI conversation/script here.]

### 4. Review and Verification

I reviewed AI-generated suggestions against the HW6 assignment requirements and our actual project progress.

- I checked that suggested documentation changes aligned with the assignment rubric.
- I reviewed the documentation to ensure it accurately described our implemented features.
- I checked that testing plans and evidence references corresponded to our actual project.
- I revised or rejected suggestions that were unnecessary or inconsistent with our project scope.

### 5. Understanding and Reflection

AI was useful for reviewing documentation requirements and identifying gaps that could otherwise be overlooked. It helped organize the remaining work and improve the clarity of our documentation.

However, AI suggestions did not replace our own decisions about the project scope or implementation. We remained responsible for deciding which requirements to prioritize and verifying that our documentation reflected the actual application.

---

## Member B — Technical & Implementation (Ruihan Gao)

### 1. AI Use Overview

**AI tools used:** Claude

**Purpose of AI use:**

I used Claude as a supporting tool during the implementation of Snow Compare. My AI-assisted tasks included:

- Reviewing the existing Flask application structure and implementation.
- Debugging API request issues with the NRCS AWDB API.
- Checking data processing and unit conversions, including snow depth conversion from meters to centimeters and SNOTEL measurements from inches to metric units.
- Reviewing the implementation of saved comparisons and duplicate prevention.
- Identifying potential issues with error handling, missing data, and input validation.
- Reviewing the HW6 rubric and identifying remaining implementation and submission requirements.
- Understanding how to generate and maintain the project's `requirements.txt`.

AI was used to help troubleshoot and review the implementation. I ran the application, tested the relevant functionality, and made the final implementation decisions.

### 2. Specification Before Prompting

#### Task 1: API Debugging and Data Processing

**Task / Feature:** Retrieve and process forecast and SNOTEL data for resort comparisons.

**Expected behavior:**
- Inputs: Resort coordinates, SNOTEL station identifiers, API request parameters, and returned API data.
- Expected outputs: Forecast and observation data that can be displayed in the comparison interface.
- Constraints: Use the actual API responses, preserve the distinction between forecast and observed data, and handle API errors without crashing the application.

**Checks:**
1. Verify that the API requests use the correct parameters.
2. Check that returned data is processed using the correct units.
3. Verify that missing or invalid responses do not cause the application to fail.

#### Task 2: Saved Comparisons

**Task / Feature:** Save and retrieve resort comparisons.

**Expected behavior:**
- Inputs: A comparison between two valid resorts.
- Expected outputs: A saved comparison that can be retrieved from the JSON file.
- Constraints: Prevent duplicate resort pairs and preserve saved data between application restarts.

**Checks:**
1. Verify that a valid comparison can be saved.
2. Verify that duplicate comparisons are handled correctly.
3. Verify that saved comparisons remain available after restarting the application.

#### Task 3: Implementation and Rubric Review

**Task / Feature:** Review the application against the HW6 requirements.

**Expected behavior:**
- Inputs: The current implementation and HW6 assignment rubric.
- Expected outputs: A list of missing requirements, potential bugs, and implementation improvements.
- Constraints: Prioritize the required MVP functionality and avoid unnecessary feature additions.

**Checks:**
1. Check that the main application flow works with live API data.
2. Check that saving and retrieving comparisons works.
3. Check that required project files and documentation are present.

### 3. AI Prompts and Generated Output

**Prompts and full transcripts:**

[Paste Ruihan's complete AI conversation/script here.]

### 4. Review and Verification

I reviewed and tested AI-assisted suggestions against the actual application.

- I ran the application locally and tested the main comparison flow.
- I checked the API request parameters and reviewed returned data to resolve API-related issues.
- I tested the unit conversion and data display behavior.
- I tested saving comparisons and handling duplicate resort pairs.
- I reviewed the application against the HW6 requirements and checked the required project files.
- I reviewed suggestions before incorporating them and made changes based on the actual behavior of the application.

### 5. Understanding and Reflection

AI was useful during implementation for explaining API behavior, identifying potential bugs, and helping troubleshoot problems that appeared during development. It also helped me review the implementation against the HW6 requirements and identify remaining tasks.

However, generated suggestions were not always correct on the first attempt. I needed to inspect the actual API responses, run the application, and test the implementation to confirm that proposed changes worked. This reinforced the importance of using AI as a debugging and review tool rather than relying on generated explanations or code without verification.

I remained responsible for the final implementation, testing, and technical decisions.