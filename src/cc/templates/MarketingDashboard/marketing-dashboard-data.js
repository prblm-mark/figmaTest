/* Marketing Dashboard — mock data. Sections and figures follow Flowbite's marketing dashboard,
 * with pounds for dollars and its internal contradictions settled (see MarketingDashboard.figma-notes.md).
 * TODO(backend:MarketingDashboard) marketing-data: every figure is mock → one analytics summary call
 *   per card, taking the card's period. */
var MD = {
  periods: ['Yesterday', 'Today', 'Last 7 days', 'Last 30 days', 'Last 90 days'],

  /* good: whether the movement is welcome. A rising bounce rate is not. */
  metrics: [
    { label: 'Live users', value: '475', delta: 1.4, good: true, versus: 'vs last day' },
    { label: 'Visitors', value: '657.8k', delta: -2, good: false, versus: 'vs last month' },
    { label: 'Views', value: '849.7k', delta: 4.2, good: true, versus: 'vs last month' },
    { label: 'Avg. time on site', value: '04:14', delta: 5, good: true, versus: 'vs last month' },
    { label: 'Bounce rate', value: '40%', delta: 2.3, good: false, versus: 'vs last month' },
    { label: 'Completions', value: '20.5k', delta: 1, good: true, versus: 'vs last month' }
  ],

  trendLabels: ['1 Dec', '6 Dec', '11 Dec', '16 Dec', '21 Dec', '26 Dec', '31 Dec'],
  trends: [
    { key: 'revenue', label: 'Revenue', value: '£163.4k', delta: -2.4, good: false, prefix: '£', suffix: 'k', data: [25.3, 22.9, 26.9, 20.2, 17.8, 25.0, 25.3] },
    { key: 'customers', label: 'Customers', value: '1.5M', delta: 1.24, good: true, prefix: '', suffix: 'k', data: [130, 235, 165, 210, 130, 345, 285] },
    { key: 'conversion', label: 'Conversion rate', value: '0.7%', delta: 2, good: true, prefix: '', suffix: '%', data: [0.7, 0.7, 0.62, 0.79, 0.62, 0.7, 0.79] }
  ],

  devices: [
    { label: 'Desktop', icon: 'monitor', share: 45, visits: '367.3k' },
    { label: 'Mobile', icon: 'smartphone', share: 35, visits: '285.7k' },
    { label: 'Tablet', icon: 'tablet', share: 20, visits: '163.3k' }
  ],

  performance: [
    { value: '163.4M', label: 'Last month website visits', delta: 4.5, good: true },
    { value: '£768k', label: 'Last month revenue', delta: -1.12, good: false },
    { value: '6,567', label: 'Avg. transactions', delta: 2, good: true },
    { value: '£117', label: 'Avg. order value', delta: -1.5, good: false },
    { value: '6,010', label: 'Customers', delta: 4.5, good: true },
    { value: '£910', label: 'Revenue per customer', delta: 3, good: true }
  ],
  targets: [
    { label: 'Visits', value: 90 }, { label: 'Revenue', value: 85 },
    { label: 'Customers', value: 70 }, { label: 'Transactions', value: 25 }
  ],

  traffic: [
    { label: 'Direct', value: 52.8 }, { label: 'Organic search', value: 26.8 }, { label: 'Referrals', value: 20.4 }
  ],

  /* Thousands. split = share of visitors on desktop / tablet / mobile. */
  referrers: [
    { label: 'Direct', views: 176.8, visitors: 76.8, split: [0.5, 0.15, 0.35] },
    { label: 'Google', views: 153.2, visitors: 15.2, split: [0.4, 0.15, 0.45] },
    { label: 'Reddit', views: 102.4, visitors: 10.4, split: [0.45, 0.1, 0.45] },
    { label: 'Twitter/X', views: 38.7, visitors: 8.7, split: [0.25, 0.1, 0.65] },
    { label: 'Product Hunt', views: 44.1, visitors: 4.1, split: [0.7, 0.1, 0.2] }
  ],

  /* Every country with sessions; the table lists the first five. Arrays are [value, up?]. */
  countries: [
    { code: 'US', name: 'United States', visitors: [345756, true], customers: [55834, true], rate: [6.19, true] },
    { code: 'GB', name: 'UK', visitors: [234233, true], customers: [23567, false], rate: [9.93, false] },
    { code: 'FR', name: 'France', visitors: [200400, false], customers: [11345, false], rate: [2.93, false] },
    { code: 'AU', name: 'Australia', visitors: [160283, true], customers: [6422, true], rate: [12.8, true] },
    { code: 'DE', name: 'Germany', visitors: [134935, false], customers: [10203, true], rate: [5.8, true] },
    { code: 'CA', visitors: [121480] }, { code: 'IN', visitors: [108912] }, { code: 'ES', visitors: [84310] },
    { code: 'BR', visitors: [71205] }, { code: 'CN', visitors: [66840] }, { code: 'IT', visitors: [58277] },
    { code: 'NL', visitors: [51930] }, { code: 'JP', visitors: [43118] }, { code: 'ZA', visitors: [28604] },
    { code: 'MX', visitors: [24377] }
  ],

  hours: ['08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00', '16:00', '17:00'],
  heat: [
    ['Mon', [412, 590, 566, 110, 980, 205, 330, 214, 604, 130]],
    ['Tue', [300, 40, 668, 790, 46, 72, 172, 486, 318, 460]],
    ['Wed', [36, 540, 52, 618, 148, 470, 96, 372, 630, 586]],
    ['Thu', [640, 590, 892, 220, 184, 258, 548, 150, 310, 366]],
    ['Fri', [142, 720, 404, 532, 918, 300, 352, 846, 620, 118]],
    ['Sat', [980, 226, 236, 588, 330, 440, 452, 410, 984, 392]],
    ['Sun', [404, 780, 802, 58, 140, 178, 146, 494, 690, 886]]
  ],

  os: [{ label: 'Windows', value: 67.3 }, { label: 'macOS', value: 32.7 }],

  /* page, pageviews, %, unique pageviews, %, avg. time, entrances, %, bounce rate */
  pages: [
    ['/home', 14882, 22.26, 10723, 22.03, '00:00:51', 8298, 53.69, 47.51],
    ['/store', 3809, 5.70, 2943, 6.05, '00:02:16', 1152, 7.45, 36.62],
    ['/sale', 3309, 4.95, 1554, 3.17, '00:01:41', 236, 1.53, 39.11],
    ['/store/apparel/mens/t-shirts', 2566, 3.84, 1890, 3.88, '00:00:36', 919, 5.95, 36.00],
    ['/store/shop-by-brand/youtube', 1718, 2.57, 1342, 2.76, '00:01:22', 1109, 7.18, 55.20],
    ['/sign-in', 1606, 2.40, 1142, 2.35, '00:00:57', 183, 1.18, 36.61],
    ['/store/bags/backpacks', 1479, 2.21, 1101, 2.26, '00:00:49', 168, 1.09, 25.15],
    ['/contact', 1325, 2.05, 873, 2.18, '00:01:29', 395, 2.79, 34.43],
    ['/sport', 1098, 1.66, 768, 1.57, '00:01:02', 86, 0.79, 62.79],
    ['/store/apparel/mens/t-shirts/quickview', 996, 1.24, 387, 0.77, '00:00:22', 9, 0.09, 10.12]
  ]
};
