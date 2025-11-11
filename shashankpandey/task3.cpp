#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <climits>
using namespace std;

// Weighted Edit Distance function (Ci: insert, Cd: delete, Cs: substitute)
// Function to calculate the weighted edit distance between two strings
int EditDistanceWeighted(string s1, string s2, int Ci, int Cd, int Cs) {
    // Get the lengths of the two strings
    int m = s1.length(), n = s2.length();
    // Create a 2D vector to store the edit distances
    vector<vector<int>> dp(m + 1, vector<int>(n + 1));

    // Initialize the first row and column of the vector
    for (int i = 0; i <= m; i++) dp[i][0] = i * Cd;
    for (int j = 0; j <= n; j++) dp[0][j] = j * Ci;

    // Iterate through the strings
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            // If the characters are the same, the edit distance is the same as the previous characters
            if (s1[i - 1] == s2[j - 1]) {
                dp[i][j] = dp[i - 1][j - 1];
            } else {
                // Otherwise, the edit distance is the minimum of the three possible operations
                dp[i][j] = min({
                    dp[i - 1][j] + Cd,       // delete
                    dp[i][j - 1] + Ci,       // insert
                    dp[i - 1][j - 1] + Cs    // substitute
                });
            }
        }
    }
    // Return the final edit distance
    return dp[m][n];
}

// Spell checker using weighted Levenshtein distance
// Function to find the closest words in the dictionary to the input word
vector<string> spellChecker(string input, vector<string> dictionary, int Ci, int Cd, int Cs) {
    // Create a vector to store the results
    vector<pair<string, int>> results;
    // Set the minimum distance to the maximum possible integer value
    int minDist = INT_MAX;

    // Loop through each word in the dictionary
    for (const string& word : dictionary) {
        // Calculate the edit distance between the input word and the current word
        int dist = EditDistanceWeighted(input, word, Ci, Cd, Cs);
        // Add the word and its distance to the results vector
        results.push_back({word, dist});
        // Update the minimum distance if the current distance is smaller
        minDist = min(minDist, dist);
    }

    // Create a vector to store the suggestions
    vector<string> suggestions;
    // Loop through the results vector
    for (auto& p : results)
        // If the distance is equal to the minimum distance or one greater than the minimum distance, add the word to the suggestions vector
        if (p.second == minDist || p.second == minDist + 1)
            suggestions.push_back(p.first);

    // Return the suggestions vector
    return suggestions;
}

int main() {
    vector<string> dict = {"cred", "bet", "shat", "that", "brad", "cart", "brat", "card"};
    vector<string> result = spellChecker("dat", dict, 1, 1, 1);

    cout << "Suggestions: ";
    for (const string& word : result)
        cout << word << " ";
    cout << endl;
    return 0;
}
