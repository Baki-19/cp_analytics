/* =========================================================
   CP ANALYTICS - CODECHEF ANALYTICS
========================================================= */


let ratingProgressionChart = null;

let comparisonProfile1 = null;

let comparisonProfile2 = null;


/* =========================================================
   LOAD DASHBOARD
========================================================= */

async function loadDashboard() {

    const usernameInput =
        document.getElementById(
            "username"
        );


    const username =
        usernameInput.value.trim();


    if (!username) {

        showStatus(
            "Please enter a CodeChef username.",
            true
        );

        return;

    }


    const button =
        document.getElementById(
            "load-button"
        );


    button.disabled = true;


    showStatus(
        "Loading profile..."
    );


    try {

        await loadProfile(
            username
        );


        await loadContestPerformance(
            username
        );

        await loadAnalytics(
            username
        );
        showStatus(
            "Profile loaded successfully."
        );

    }

    catch (error) {

        console.error(
            "Dashboard error:",
            error
        );


        showStatus(
            error.message ||
            "Unable to load profile.",
            true
        );

    }

    finally {

        button.disabled = false;

    }

}


/* =========================================================
   LOAD PROFILE
========================================================= */

async function loadProfile(
    username
) {

    const response =
        await fetch(
            `/api/profile/${encodeURIComponent(username)}`
        );


    if (!response.ok) {

        throw await getApiError(
            response,
            "Unable to load profile."
        );

    }


    const data =
        await response.json();


    displayProfile(
        data
    );


    displayRatingProgressionChart(
        data.rating_history || []
    );


    displayContestHistory(
        data.rating_history || []
    );

}


/* =========================================================
   DISPLAY PROFILE
========================================================= */

function displayProfile(
    data
) {

    const username =
        document.getElementById(
            "profile-username"
        );


    const rating =
        document.getElementById(
            "profile-rating"
        );


    const maxRating =
        document.getElementById(
            "profile-max-rating"
        );


    const globalRank =
        document.getElementById(
            "profile-global-rank"
        );


    username.textContent =
        data.username || "-";


    rating.textContent =
        formatNumber(
            data.current_rating
        );


    maxRating.textContent =
        formatNumber(
            data.max_rating
        );


    /*
     * Global rank may not be included
     * in every profile response.
     */

    globalRank.textContent =
        data.global_rank !== null &&
        data.global_rank !== undefined
            ? formatNumber(
                data.global_rank
            )
            : "-";

}


/* =========================================================
   LOAD CONTEST PERFORMANCE
========================================================= */

async function loadContestPerformance(
    username
) {

    const response =
        await fetch(
            `/api/users/${encodeURIComponent(username)}/contest-performance`
        );


    if (!response.ok) {

        throw await getApiError(
            response,
            "Unable to load contest performance."
        );

    }


    const data =
        await response.json();


    displayContestPerformance(
        data
    );

}

async function loadAnalytics(
    username
) {

    const response =
        await fetch(
            `/api/users/${encodeURIComponent(username)}/analytics`
        );


    if (!response.ok) {

        throw await getApiError(
            response,
            "Unable to load analytics."
        );

    }


    const data =
        await response.json();


    displayAnalytics(
        data
    );

}


function displayAnalytics(
    data
) {

    document.getElementById(
        "average-rating"
    ).textContent =
        data.average_rating !== null &&
        data.average_rating !== undefined
            ? Number(
                data.average_rating
            ).toLocaleString()
            : "-";


    const overallChange =
        data.rating_change_overall;


    const overallChangeElement =
        document.getElementById(
            "overall-rating-change"
        );


    overallChangeElement.textContent =
        overallChange !== null &&
        overallChange !== undefined
            ? formatRatingChange(
                overallChange
            )
            : "-";


    document.getElementById(
        "rating-volatility"
    ).textContent =
        data.rating_volatility !== null &&
        data.rating_volatility !== undefined
            ? Number(
                data.rating_volatility
            ).toLocaleString(
                undefined,
                {
                    maximumFractionDigits: 2
                }
            )
            : "-";


    document.getElementById(
        "recent-trend"
    ).textContent =
        data.recent_trend
            ? data.recent_trend
            : "-";


    document.getElementById(
        "rating-increases"
    ).textContent =
        formatNumber(
            data.rating_increases
        );


    document.getElementById(
        "rating-decreases"
    ).textContent =
        formatNumber(
            data.rating_decreases
        );


    displayBestContest(
        data.best_contest
    );


    displayWorstContest(
        data.worst_contest
    );

}
function displayBestContest(
    contest
) {

    const element =
        document.getElementById(
            "best-contest"
        );


    if (!contest) {

        element.textContent =
            "-";

        return;

    }


    element.textContent =
        `${contest.name || "-"} — ` +
        `Rank: ${formatNumber(contest.rank)} — ` +
        `Rating: ${formatRatingChange(
            contest.rating_change
        )}`;

}
function displayWorstContest(
    contest
) {

    const element =
        document.getElementById(
            "worst-contest"
        );


    if (!contest) {

        element.textContent =
            "-";

        return;

    }


    element.textContent =
        `${contest.name || "-"} — ` +
        `Rank: ${formatNumber(contest.rank)} — ` +
        `Rating: ${formatRatingChange(
            contest.rating_change
        )}`;

}
/* =========================================================
   DISPLAY CONTEST PERFORMANCE
========================================================= */

function displayContestPerformance(
    data
) {

    document.getElementById(
        "best-rank"
    ).textContent =
        data.best_rank !== null &&
        data.best_rank !== undefined
            ? formatNumber(
                data.best_rank
            )
            : "-";


    document.getElementById(
        "average-rank"
    ).textContent =
        data.average_rank !== null &&
        data.average_rank !== undefined
            ? Number(
                data.average_rank
            ).toLocaleString(): "-";


    document.getElementById(
        "best-rating"
    ).textContent =
        formatNumber(
            data.best_rating
        );


    document.getElementById(
        "highest-rating-gain"
    ).textContent =
        data.highest_rating_gain !== null &&
        data.highest_rating_gain !== undefined
            ? formatRatingChange(
                data.highest_rating_gain
            )
            : "-";


    document.getElementById(
        "positive-changes"
    ).textContent =
        formatNumber(
            data.positive_changes
        );


    document.getElementById(
        "negative-changes"
    ).textContent =
        formatNumber(
            data.negative_changes
        );


    displayRatingProgressionChart(
        data.rating_changes || []
    );


    displayContestHistory(
        data.rating_changes || []
    );

}


/* =========================================================
   RATING CHANGE FORMAT
========================================================= */

function formatRatingChange(
    value
) {

    if (
        value === null ||
        value === undefined
    ) {

        return "-";

    }


    const number =
        Number(value);


    if (Number.isNaN(number)) {

        return "-";

    }


    if (number > 0) {

        return `+${number}`;

    }


    return number.toString();

}


/* =========================================================
   RATING PROGRESSION CHART
========================================================= */

function displayRatingProgressionChart(
    contests
) {

    const canvas =
        document.getElementById(
            "rating-progression-chart"
        );


    if (!canvas) {

        return;

    }


    if (ratingProgressionChart) {

        ratingProgressionChart.destroy();

        ratingProgressionChart = null;

    }


    if (
        !Array.isArray(contests) ||
        contests.length === 0
    ) {

        return;

    }


    const labels =
        contests.map(
            contest =>
                contest.date || ""
        );


    const ratings =
        contests.map(
            contest =>
                Number(
                    contest.rating || 0
                )
        );


    ratingProgressionChart =
        new Chart(
            canvas.getContext("2d"),
            {

                type: "line",


                data: {

                    labels: labels,

                    datasets: [

                        {

                            label:
                                "CodeChef Rating",

                            data: ratings,

                            borderWidth: 2,

                            tension: 0.25,

                            fill: false,

                            pointRadius: 4,

                            pointHoverRadius: 6

                        }

                    ]

                },


                options: {

                    responsive: true,

                    maintainAspectRatio:
                        false,


                    interaction: {

                        mode: "nearest",

                        intersect: true

                    },


                    plugins: {

                        legend: {

                            display: false

                        },


                        tooltip: {

                            enabled: true,


                            callbacks: {

                                title:
                                    function(
                                        tooltipItems
                                    ) {

                                        if (
                                            !tooltipItems ||
                                            tooltipItems.length === 0
                                        ) {

                                            return "";

                                        }


                                        const index =
                                            tooltipItems[0]
                                                .dataIndex;


                                        const contest =
                                            contests[index];


                                        return (
                                            contest &&
                                            contest.contest_name
                                        ) || "Contest";

                                    },


                                label:
                                    function(
                                        context
                                    ) {

                                        const contest =
                                            contests[
                                                context.dataIndex
                                            ];


                                        if (!contest) {

                                            return "";

                                        }


                                        const rating =
                                            Number(
                                                contest.rating || 0
                                            );


                                        const change =
                                            Number(
                                                contest.rating_change || 0
                                            );


                                        const rank =
                                            contest.rank;


                                        return [

                                            `Rating: ${rating.toLocaleString()} (${formatRatingChange(change)})`,

                                            `Date: ${contest.date || "-"}`,

                                            `Global Rank: ${
                                                rank !== null &&
                                                rank !== undefined
                                                    ? Number(
                                                        rank
                                                    ).toLocaleString()
                                                    : "-"
                                            }`

                                        ];

                                    }

                            }

                        }

                    },


                    scales: {

                        y: {

                            beginAtZero: false,

                            title: {

                                display: true,

                                text:
                                    "Rating"

                            }

                        },


                        x: {

                            ticks: {

                                display: false

                            },

                            title: {

                                display: false

                            },

                            grid: {

                                display: false

                            }

                        }

                    }

                }

            }
        );

}


/* =========================================================
   CONTEST HISTORY
========================================================= */

function displayContestHistory(
    contests
) {

    const tbody =
        document.getElementById(
            "contest-history-body"
        );


    if (!tbody) {

        return;

    }


    tbody.innerHTML = "";


    if (
        !Array.isArray(contests) ||
        contests.length === 0
    ) {

        tbody.innerHTML = `

            <tr>

                <td colspan="5">
                    No contest data available.
                </td>

            </tr>

        `;

        return;

    }


    const sortedContests =
        [...contests].reverse();


    sortedContests.forEach(
        contest => {

            const row =
                document.createElement(
                    "tr"
                );


            const contestCell =
                document.createElement(
                    "td"
                );


            contestCell.textContent =
                contest.contest_name ||
                "-";


            const dateCell =
                document.createElement(
                    "td"
                );


            dateCell.textContent =
                contest.date ||
                "-";


            const ratingCell =
                document.createElement(
                    "td"
                );


            ratingCell.textContent =
                formatNumber(
                    contest.rating
                );


            const changeCell =
                document.createElement(
                    "td"
                );


            const change =
                Number(
                    contest.rating_change || 0
                );


            changeCell.textContent =
                formatRatingChange(
                    change
                );


            if (change > 0) {

                changeCell.className =
                    "rating-positive";

            }

            else if (change < 0) {

                changeCell.className =
                    "rating-negative";

            }


            const rankCell =
                document.createElement(
                    "td"
                );


            rankCell.textContent =
                contest.rank !== null &&
                contest.rank !== undefined
                    ? formatNumber(
                        contest.rank
                    )
                    : "-";


            row.appendChild(
                contestCell
            );

            row.appendChild(
                dateCell
            );

            row.appendChild(
                ratingCell
            );

            row.appendChild(
                changeCell
            );

            row.appendChild(
                rankCell
            );


            tbody.appendChild(
                row
            );

        }
    );

}


/* =========================================================
   COMPARE PROFILE SEARCH
========================================================= */

async function searchCompareProfile(
    slot
) {

    const usernameInput =
        document.getElementById(
            `compare-username-${slot}`
        );


    const status =
        document.getElementById(
            `compare-profile-${slot}-status`
        );


    const button =
        document.getElementById(
            `search-profile-${slot}`
        );


    const username =
        usernameInput.value.trim();


    if (!username) {

        status.textContent =
            "Please enter a CodeChef username.";

        status.className =
            "status error";

        return;

    }


    button.disabled = true;


    status.textContent =
        "Searching...";

    status.className =
        "status";


    try {

        const response =
            await fetch(
                `/api/profile/${encodeURIComponent(username)}`
            );


        if (!response.ok) {

            throw await getApiError(
                response,
                "Unable to find CodeChef profile."
            );

        }


        const data =
            await response.json();


        const profile = {

            platform:
                "codechef",

            username:
                data.username ||
                username

        };


        if (slot === 1) {

            comparisonProfile1 =
                profile;

        }

        else {

            comparisonProfile2 =
                profile;

        }


        status.textContent =
            `Profile found: ${profile.username}`;

        status.className =
            "status";


        updateCompareButton();

    }

    catch (error) {

        console.error(
            "Compare profile search error:",
            error
        );


        if (slot === 1) {

            comparisonProfile1 =
                null;

        }

        else {

            comparisonProfile2 =
                null;

        }


        status.textContent =
            error.message ||
            "Unable to find profile.";

        status.className =
            "status error";


        updateCompareButton();

    }

    finally {

        button.disabled = false;

    }

}


/* =========================================================
   UPDATE COMPARE BUTTON
========================================================= */

function updateCompareButton() {

    const button =
        document.getElementById(
            "compare-button"
        );


    if (!button) {

        return;

    }


    button.disabled =
        !comparisonProfile1 ||
        !comparisonProfile2;

}


/* =========================================================
   COMPARE PROFILES
========================================================= */

async function compareProfiles() {

    if (
        !comparisonProfile1 ||
        !comparisonProfile2
    ) {

        return;

    }


    const status =
        document.getElementById(
            "compare-status"
        );


    const results =
        document.getElementById(
            "compare-results"
        );


    const button =
        document.getElementById(
            "compare-button"
        );


    button.disabled = true;


    status.textContent =
        "Comparing profiles...";

    status.className =
        "status";


    results.innerHTML =
        "";


    try {

        const profile1 =
            comparisonProfile1;


        const profile2 =
            comparisonProfile2;


        /*
         * Current backend still uses:
         *
         * /api/compare/{platform1}/{username1}/{platform2}/{username2}
         *
         * Since this project is CodeChef-specific,
         * both platforms are hardcoded to CodeChef.
         */

        const response =
            await fetch(
                `/api/compare/` +
                `${encodeURIComponent(profile1.username)}/` +
                `${encodeURIComponent(profile2.username)}`
            );


        if (!response.ok) {

            throw await getApiError(
                response,
                "Comparison failed."
            );

        }


        const data =
            await response.json();


        displayComparison(
            data
        );


        status.textContent =
            "Profiles compared successfully.";

        status.className =
            "status";

    }

    catch (error) {

        console.error(
            "Compare error:",
            error
        );


        status.textContent =
            error.message ||
            "Unable to compare profiles.";

        status.className =
            "status error";

    }

    finally {

        updateCompareButton();

    }

}


/* =========================================================
   DISPLAY COMPARISON
========================================================= */

function displayComparison(
    data
) {

    const results =
        document.getElementById(
            "compare-results"
        );


    if (!results) {

        return;

    }


    const user1 =
        data.user1;


    const user2 =
        data.user2;


    if (!user1 || !user2) {

        results.innerHTML = `

            <p class="no-data">
                Comparison data is unavailable.
            </p>

        `;

        return;

    }


    const metrics = [

        {

            name:
                "Current Rating",

            value1:
                user1.current_rating,

            value2:
                user2.current_rating,

            higherIsBetter:
                true

        },


        {

            name:
                "Max Rating",

            value1:
                user1.max_rating,

            value2:
                user2.max_rating,

            higherIsBetter:
                true

        },


        {

            name:
                "Contests Participated",

            value1:
                user1.contests_participated,

            value2:
                user2.contests_participated,

            higherIsBetter:
                null

        },


        {

            name:
                "Best Rank",

            value1:
                user1.best_rank,

            value2:
                user2.best_rank,

            higherIsBetter:
                false

        },


        {

            name:
                "Average Rank",

            value1:
                user1.average_rank,

            value2:
                user2.average_rank,

            higherIsBetter:
                false

        },


        {

            name:
                "Rating Increases",

            value1:
                user1.rating_increases,

            value2:
                user2.rating_increases,

            higherIsBetter:
                true

        },


        {

            name:
                "Rating Decreases",

            value1:
                user1.rating_decreases,

            value2:
                user2.rating_decreases,

            higherIsBetter:
                false

        },


        {

            name:
                "Average Rating",

            value1:
                user1.average_rating,

            value2:
                user2.average_rating,

            higherIsBetter:
                true

        },


        {

            name:
                "Overall Rating Change",

            value1:
                user1.rating_change_overall,

            value2:
                user2.rating_change_overall,

            higherIsBetter:
                true

        }

    ];


    let rows = "";


    metrics.forEach(
        metric => {

            const value1 =
                Number(
                    metric.value1
                );


            const value2 =
                Number(
                    metric.value2
                );


            let class1 =
                "";


            let class2 =
                "";


            if (
                metric.higherIsBetter !== null &&
                !Number.isNaN(value1) &&
                !Number.isNaN(value2) &&
                value1 !== value2
            ) {

                if (
                    metric.higherIsBetter
                ) {

                    if (
                        value1 > value2
                    ) {

                        class1 =
                            "comparison-better";

                    }

                    else {

                        class2 =
                            "comparison-better";

                    }

                }

                else {

                    if (
                        value1 < value2
                    ) {

                        class1 =
                            "comparison-better";

                    }

                    else {

                        class2 =
                            "comparison-better";

                    }

                }

            }


            rows += `

                <tr>

                    <td>
                        ${escapeHtml(
                            metric.name
                        )}
                    </td>


                    <td class="${class1}">

                        ${formatComparisonNumber(
                            metric.value1
                        )}

                    </td>


                    <td class="${class2}">

                        ${formatComparisonNumber(
                            metric.value2
                        )}

                    </td>

                </tr>

            `;

        }
    );


    results.innerHTML = `

        <div class="comparison-table-wrapper">

            <table class="comparison-table">

                <thead>

                    <tr>

                        <th>
                            Metric
                        </th>


                        <th>
                            ${escapeHtml(
                                user1.username
                            )}
                        </th>


                        <th>
                            ${escapeHtml(
                                user2.username
                            )}
                        </th>

                    </tr>

                </thead>


                <tbody>

                    ${rows}

                </tbody>

            </table>

        </div>


        <div class="comparison-summary">

            <div class="comparison-summary-card">

                <span>
                    ${escapeHtml(
                        user1.username
                    )}
                </span>

                <strong>
                    ${escapeHtml(
                        user1.recent_trend ||
                        "-"
                    )}
                </strong>

            </div>


            <div class="comparison-summary-card">

                <span>
                    ${escapeHtml(
                        user2.username
                    )}
                </span>

                <strong>
                    ${escapeHtml(
                        user2.recent_trend ||
                        "-"
                    )}
                </strong>

            </div>

        </div>

    `;

}


/* =========================================================
   FORMATTING
========================================================= */

function formatNumber(
    value
) {

    if (
        value === null ||
        value === undefined
    ) {

        return "-";

    }


    const number =
        Number(value);


    if (Number.isNaN(number)) {

        return "-";

    }


    return number.toLocaleString();

}


function formatComparisonNumber(
    value
) {

    if (
        value === null ||
        value === undefined
    ) {

        return "-";

    }


    const number =
        Number(value);


    if (Number.isNaN(number)) {

        return "-";

    }


    return number.toLocaleString(
        undefined,
        {
            maximumFractionDigits: 2
        }
    );

}


/* =========================================================
   HTML ESCAPING
========================================================= */

function escapeHtml(
    value
) {

    const div =
        document.createElement(
            "div"
        );


    div.textContent =
        value === null ||
        value === undefined
            ? ""
            : String(value);


    return div.innerHTML;

}


/* =========================================================
   API ERROR HANDLING
========================================================= */

async function getApiError(
    response,
    fallback
) {

    let message =
        fallback;


    try {

        const error =
            await response.json();


        if (
            error &&
            error.detail
        ) {

            message =
                error.detail;

        }

    }

    catch {

        // Ignore JSON parsing errors

    }


    return new Error(
        message
    );

}


/* =========================================================
   STATUS
========================================================= */

function showStatus(
    message,
    isError = false
) {

    const status =
        document.getElementById(
            "status"
        );


    if (!status) {

        return;

    }


    status.textContent =
        message;


    status.className =
        isError
            ? "status error"
            : "status";

}


/* =========================================================
   ENTER KEY - MAIN SEARCH
========================================================= */

const usernameInput =
    document.getElementById(
        "username"
    );


if (usernameInput) {

    usernameInput.addEventListener(
        "keydown",
        function(event) {

            if (
                event.key === "Enter"
            ) {

                loadDashboard();

            }

        }
    );

}


/* =========================================================
   ENTER KEY - COMPARE SEARCH
========================================================= */

const compareUsername1 =
    document.getElementById(
        "compare-username-1"
    );


if (compareUsername1) {

    compareUsername1.addEventListener(
        "keydown",
        function(event) {

            if (
                event.key === "Enter"
            ) {

                searchCompareProfile(1);

            }

        }
    );

}


const compareUsername2 =
    document.getElementById(
        "compare-username-2"
    );


if (compareUsername2) {

    compareUsername2.addEventListener(
        "keydown",
        function(event) {

            if (
                event.key === "Enter"
            ) {

                searchCompareProfile(2);

            }

        }
    );

}