# data.py

OUTSTANDING_TOTAL = 3219
GRAND_TOTAL = 5000

KPI_CARDS = [
    {"title": "PENDING REVIEW", "count": "2,733", "today": 1, "may": 7, "year": 257, "color": "#3498db"},
    {"title": "PENDING APPROVE", "count": "434", "today": 0, "may": 7, "year": 47, "color": "#f39c12"},
    {"title": "PENDING MANAGER", "count": "52", "today": 0, "may": 1, "year": 10, "color": "#9b59b6"},
    {"title": "CLOSE REJECT", "count": "541", "today": 0, "may": 10, "year": 65, "color": "#e74c3c"},
    {"title": "CLOSE ACCEPT", "count": "1,240", "today": 0, "may": 25, "year": 157, "color": "#2ecc71"},
    {"title": "PBA", "count": "934", "today": 0, "may": 0, "year": 0, "color": "#d35400"},
    {"title": "EDD", "count": "1,776", "today": 0, "may": 15, "year": 91, "color": "#1abc9c"}
]

STATUS_DATA = [
    {"status": "CLOSE ACCEPT", "count": 1240, "pct": 24.8, "color": "#2ecc71"},
    {"status": "PENDING REVIEW", "count": 2733, "pct": 54.7, "color": "#3498db"},
    {"status": "CLOSE REJECT", "count": 541, "pct": 10.8, "color": "#e74c3c"},
    {"status": "PENDING APPROVE", "count": 434, "pct": 8.7, "color": "#f39c12"},
    {"status": "PENDING MANAGER", "count": 52, "pct": 1.0, "color": "#9b59b6"},
]

BRANCH_DATA = [
    {"branch": "Main Office (HQ)", "pending": 1050, "approved": 420, "rejected": 110, "total": 1580, "pct": 31.6},
    {"branch": "Northside Hub", "pending": 820, "approved": 280, "rejected": 85, "total": 1185, "pct": 23.7},
    {"branch": "East Coast Branch", "pending": 610, "approved": 210, "rejected": 60, "total": 880, "pct": 17.6},
    {"branch": "West End Center", "pending": 490, "approved": 190, "rejected": 45, "total": 725, "pct": 14.5},
    {"branch": "Southern District", "pending": 249, "approved": 140, "rejected": 241, "total": 630, "pct": 12.6},
]

MONTHLY_STACKED_DATA = [
    {"month": "Jan 2023", "accept": 29, "review": 60, "reject": 12, "approve": 7,  "manager": 1, "total": 109},
    {"month": "Feb 2023", "accept": 21, "review": 71, "reject": 19, "approve": 16, "manager": 4, "total": 131},
    {"month": "Mar 2023", "accept": 32, "review": 54, "reject": 9,  "approve": 8,  "manager": 1, "total": 104},
    {"month": "Apr 2023", "accept": 28, "review": 57, "reject": 14, "approve": 13, "manager": 0, "total": 112},
    {"month": "May 2023", "accept": 24, "review": 65, "reject": 16, "approve": 10, "manager": 1, "total": 116},
    {"month": "Jun 2023", "accept": 30, "review": 58, "reject": 11, "approve": 9,  "manager": 2, "total": 110},
    {"month": "Jul 2023", "accept": 26, "review": 62, "reject": 13, "approve": 12, "manager": 1, "total": 114},
    {"month": "Aug 2023", "accept": 35, "review": 51, "reject": 10, "approve": 7,  "manager": 1, "total": 104},
    {"month": "Sep 2023", "accept": 23, "review": 68, "reject": 17, "approve": 14, "manager": 3, "total": 125},
    {"month": "Oct 2023", "accept": 29, "review": 56, "reject": 15, "approve": 8,  "manager": 0, "total": 108},
    {"month": "Nov 2023", "accept": 27, "review": 64, "reject": 12, "approve": 11, "manager": 2, "total": 116},
    {"month": "Dec 2023", "accept": 31, "review": 59, "reject": 9,  "approve": 10, "manager": 1, "total": 110},
    {"month": "Jan 2024", "accept": 20, "review": 70, "reject": 18, "approve": 15, "manager": 3, "total": 126},
    {"month": "Feb 2024", "accept": 34, "review": 53, "reject": 14, "approve": 6,  "manager": 1, "total": 108},
    {"month": "Mar 2024", "accept": 28, "review": 61, "reject": 11, "approve": 9,  "manager": 1, "total": 110},
    {"month": "Apr 2024", "accept": 25, "review": 67, "reject": 16, "approve": 13, "manager": 2, "total": 123},
    {"month": "May 2024", "accept": 32, "review": 58, "reject": 13, "approve": 8,  "manager": 0, "total": 111},
    {"month": "Jun 2024", "accept": 26, "review": 63, "reject": 10, "approve": 11, "manager": 1, "total": 111},
    {"month": "Jul 2024", "accept": 30, "review": 55, "reject": 15, "approve": 7,  "manager": 2, "total": 109},
    {"month": "Aug 2024", "accept": 29, "review": 60, "reject": 12, "approve": 9,  "manager": 1, "total": 111},
    {"month": "Sep 2024", "accept": 21, "review": 72, "reject": 19, "approve": 14, "manager": 3, "total": 129},
    {"month": "Oct 2024", "accept": 35, "review": 66, "reject": 8,  "approve": 10, "manager": 0, "total": 119},
    {"month": "Nov 2024", "accept": 27, "review": 54, "reject": 11, "approve": 8,  "manager": 1, "total": 101},
    {"month": "Dec 2024", "accept": 24, "review": 59, "reject": 14, "approve": 12, "manager": 2, "total": 111},
    {"month": "Jan 2025", "accept": 31, "review": 61, "reject": 10, "approve": 6,  "manager": 1, "total": 109},
    {"month": "Feb 2025", "accept": 19, "review": 68, "reject": 20, "approve": 15, "manager": 4, "total": 126},
    {"month": "Mar 2025", "accept": 33, "review": 52, "reject": 13, "approve": 10, "manager": 1, "total": 109},
    {"month": "Apr 2025", "accept": 28, "review": 65, "reject": 9,  "approve": 9,  "manager": 1, "total": 112},
    {"month": "May 2025", "accept": 25, "review": 60, "reject": 16, "approve": 11, "manager": 2, "total": 114},
    {"month": "Jun 2025", "accept": 30, "review": 55, "reject": 12, "approve": 7,  "manager": 0, "total": 104},
    {"month": "Jul 2025", "accept": 22, "review": 71, "reject": 18, "approve": 14, "manager": 3, "total": 128},
    {"month": "Aug 2025", "accept": 34, "review": 58, "reject": 11, "approve": 8,  "manager": 1, "total": 112},
    {"month": "Sep 2025", "accept": 27, "review": 63, "reject": 14, "approve": 12, "manager": 2, "total": 118},
    {"month": "Oct 2025", "accept": 29, "review": 74, "reject": 15, "approve": 9,  "manager": 1, "total": 128},
    {"month": "Nov 2025", "accept": 35, "review": 49, "reject": 5,  "approve": 10, "manager": 1, "total": 100},
    {"month": "Dec 2025", "accept": 20, "review": 69, "reject": 9,  "approve": 11, "manager": 2, "total": 111},
    {"month": "Jan 2026", "accept": 31, "review": 67, "reject": 10, "approve": 9,  "manager": 3, "total": 120},
    {"month": "Feb 2026", "accept": 26, "review": 64, "reject": 11, "approve": 6,  "manager": 2, "total": 109},
    {"month": "Mar 2026", "accept": 32, "review": 57, "reject": 17, "approve": 8,  "manager": 1, "total": 115},
    {"month": "Apr 2026", "accept": 26, "review": 62, "reject": 17, "approve": 5,  "manager": 1, "total": 111},
    {"month": "May 2026", "accept": 2,  "review": 7,  "reject": 0,  "approve": 1,  "manager": 0, "total": 10}
]

MONTHLY_TABLE_DATA = [
    {"month": "Jan-23", "low": [4,0,0,4], "med": [12,3,0,15], "high": [8,2,1,11], "sub": [24,5,1,30]},
    {"month": "Feb-23", "low": [2,1,0,3], "med": [15,4,1,20], "high": [10,4,0,14], "sub": [27,9,1,37]},
    {"month": "Mar-23", "low": [6,0,0,6], "med": [18,2,0,20], "high": [7,3,0,10], "sub": [31,5,0,36]},
    {"month": "Apr-23", "low": [3,0,0,3], "med": [14,5,1,20], "high": [12,5,0,17], "sub": [29,10,1,40]},
    {"month": "May-23", "low": [5,1,0,6], "med": [11,3,0,14], "high": [9,4,1,14], "sub": [25,8,1,34]},
    {"month": "Jun-23", "low": [4,0,0,4], "med": [16,4,0,20], "high": [11,2,0,13], "sub": [31,6,0,37]},
    {"month": "Jul-23", "low": [7,0,0,7], "med": [13,2,1,16], "high": [8,3,0,11], "sub": [28,5,1,34]},
    {"month": "Aug-23", "low": [2,0,0,2], "med": [19,5,0,24], "high": [14,6,1,21], "sub": [35,11,1,47]},
    {"month": "Sep-23", "low": [5,1,0,6], "med": [12,3,0,15], "high": [10,4,0,14], "sub": [27,8,0,35]},
    {"month": "Oct-23", "low": [3,0,0,3], "med": [17,4,1,22], "high": [9,2,0,11], "sub": [29,6,1,36]},
    {"month": "Nov-23", "low": [6,0,0,6], "med": [14,3,0,17], "high": [11,5,0,16], "sub": [31,8,0,39]},
    {"month": "Dec-23", "low": [4,1,0,5], "med": [11,2,0,13], "high": [8,3,1,12], "sub": [23,6,1,30]},
    {"month": "Jan-24", "low": [5,0,0,5], "med": [15,4,0,19], "high": [12,5,0,17], "sub": [32,9,0,41]},
    {"month": "Feb-24", "low": [2,0,0,2], "med": [18,5,1,24], "high": [10,3,0,13], "sub": [30,8,1,39]},
    {"month": "Mar-24", "low": [7,1,0,8], "med": [13,3,0,16], "high": [9,4,0,13], "sub": [29,8,0,37]},
    {"month": "Apr-24", "low": [3,0,0,3], "med": [16,4,0,20], "high": [11,6,1,18], "sub": [30,10,1,41]},
    {"month": "May-24", "low": [6,0,0,6], "med": [12,2,0,14], "high": [8,3,0,11], "sub": [26,5,0,31]},
    {"month": "Jun-24", "low": [4,1,0,5], "med": [17,5,1,23], "high": [13,4,0,17], "sub": [34,10,1,45]},
    {"month": "Jul-24", "low": [5,0,0,5], "med": [14,3,0,17], "high": [10,5,0,15], "sub": [29,8,0,37]},
    {"month": "Aug-24", "low": [2,0,0,2], "med": [19,6,0,25], "high": [12,4,1,17], "sub": [33,10,1,44]},
    {"month": "Sep-24", "low": [8,1,0,9], "med": [11,2,0,13], "high": [9,3,0,12], "sub": [28,6,0,34]},
    {"month": "Oct-24", "low": [3,0,0,3], "med": [15,4,1,20], "high": [14,7,0,21], "sub": [32,11,1,44]},
    {"month": "Nov-24", "low": [6,0,0,6], "med": [13,3,0,16], "high": [8,2,0,10], "sub": [27,5,0,32]},
    {"month": "Dec-24", "low": [4,1,0,5], "med": [16,5,0,21], "high": [11,4,1,16], "sub": [31,10,1,42]}
]