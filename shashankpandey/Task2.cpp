#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

// Function to calculate the weighted edit distance between two strings
int Edit_distance_weighted(string s1, string s2, int Ci, int Cd, int Cs) {
    // Get the lengths of the two strings
    int m = s1.length(), n = s2.length();
    // Create a 2D vector to store the edit distances
    vector<vector<int>> dp(m+1, vector<int>(n+1));

    // Initialize the first row and column of the vector
    for (int i = 0; i <= m; i++) dp[i][0] = i * Cd;
    for (int j = 0; j <= n; j++) dp[0][j] = j * Ci;

    // Iterate through the strings and calculate the edit distances
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            // If the characters are the same, the edit distance is the same as the previous diagonal value
            if (s1[i-1] == s2[j-1])
                dp[i][j] = dp[i-1][j-1];
            // Otherwise, the edit distance is the minimum of the three possible operations (insert, delete, substitute)
            else
                dp[i][j] = min({dp[i-1][j] + Cd, dp[i][j-1] + Ci, dp[i-1][j-1] + Cs});
        }
    }
    // Return the final edit distance
    return dp[m][n];
}
int main() {
    // Calculate the edit distance between "kitten" and "sitting" with weights of 1, 2, and 3 for insertions, deletions, and substitutions respectively
    cout << Edit_distance_weighted("kitten", "sitting", 1, 2, 3) << endl; 
    // Calculate the edit distance between "flaw" and "lawn" with weights of 2, 2, and 1 for insertions, deletions, and substitutions respectively
    cout << Edit_distance_weighted("flaw", "lawn", 2, 2, 1) << endl;      
    // Calculate the edit distance between "algorithm" and "logarithm" with weights of 1, 3, and 2 for insertions, deletions, and substitutions respectively
    cout << Edit_distance_weighted("algorithm", "logarithm", 1, 3, 2) << endl; 
        return 0;
}
