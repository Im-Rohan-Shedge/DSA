class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        queue<char> q;
        unordered_set<char> seen;
        int maxlen=0;
        for (char ch:s){
            while(seen.count(ch)){
                seen.erase(q.front());
                q.pop();
            }
            q.push(ch);
            seen.insert(ch);
            maxlen=max(maxlen,(int)q.size());
        }
        return maxlen;
    }
};