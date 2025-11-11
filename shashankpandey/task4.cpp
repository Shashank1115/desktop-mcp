#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;
int EditDistanceOptimized(string s1, string s2) {
    // Initialize the length of the two strings
    int m = s1.length(), n = s2.length();
    // Create two vectors to store the previous and current edit distances
    vector<int> prev(n + 1), curr(n + 1);

    // Initialize the first row of the edit distance matrix
    for (int j = 0; j <= n; j++) prev[j] = j;

    // Iterate through the characters of the first string
    for (int i = 1; i <= m; i++) {
        // Initialize the first column of the edit distance matrix
        curr[0] = i;
        // Iterate through the characters of the second string
        for (int j = 1; j <= n; j++) {
            // If the characters are the same, the edit distance is the same as the previous row and column
            if (s1[i - 1] == s2[j - 1])
                curr[j] = prev[j - 1];
            // Otherwise, the edit distance is the minimum of the previous row, previous column, and previous diagonal plus one
            else
                curr[j] = 1 + min({prev[j], curr[j - 1], prev[j - 1]});
        }
        // Update the previous row to be the current row
        prev = curr;
    }
    // Return the edit distance between the two strings
    return prev[n];
}
int main() {
    cout << EditDistanceOptimized("kitten", "sitting") << endl;    // Expected: 3
    cout << EditDistanceOptimized("flaw", "lawn") << endl;         // Expected: 2
    cout << EditDistanceOptimized("algorithm", "logarithm") << endl; // Expected: 3
    return 0;
}

