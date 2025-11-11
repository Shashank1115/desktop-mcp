#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

// Function to calculate the edit distance between two strings
int Edit_distance(string s1, string s2) {
    // Get the lengths of the two strings
    int m = s1.length(), n = s2.length();
    // Create a 2D vector to store the edit distances
    vector<vector<int>> dp(m+1, vector<int>(n+1));

    // Initialize the first row and column of the vector
    for (int i = 0; i <= m; i++)
        dp[i][0] = i;
    for (int j = 0; j <= n; j++)
        dp[0][j] = j;

    // Iterate through the strings
    for (int i = 1; i <= m; i++) {
        for (int j = 1; j <= n; j++) {
            // If the characters are the same, the edit distance is the same as the previous characters
            if (s1[i-1] == s2[j-1])
                dp[i][j] = dp[i-1][j-1];
            // Otherwise, the edit distance is the minimum of the three possible operations (insert, delete, replace)
            else
                dp[i][j] = 1 + min({dp[i-1][j], dp[i][j-1], dp[i-1][j-1]});
        }
    }
    // Return the edit distance between the two strings
    return dp[m][n];
}
int main() {
    cout << Edit_distance("kitten", "sitting") << endl;    
    cout << Edit_distance("flaw", "lawn") << endl;         
    cout << Edit_distance("algorithm", "logarithm") << endl; 
    return 0;
}
