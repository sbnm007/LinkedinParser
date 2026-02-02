window._salesNavScraper = {
  leads: new Map(),
  running: false,

  extractVisible() {
    document.querySelectorAll('ol li').forEach(li => {
      try {
        const nameEl    = li.querySelector('span[data-anonymize="person-name"]');
        const positionEl = li.querySelector('span[data-anonymize="title"]');
        const companyEl  = li.querySelector('a[data-anonymize="company-name"]');

        const name     = nameEl    ? nameEl.innerText.trim()    : '';
        const position = positionEl ? positionEl.innerText.trim() : '';
        const company  = companyEl  ? companyEl.innerText.trim()  : '';

        if (!name) return;

        // Find the profile link element
        const profileLinkEl = li.querySelector('a[href^="/sales/lead/"]') ||
                              li.querySelector('a[data-lead-search-result="profile-link"]');

        let publicProfileUrl = '';

        if (profileLinkEl) {
          const href = profileLinkEl.getAttribute('href');
          // Extract the base64-like ID before comma or query params
          const idMatch = href.match(/\/lead\/([^,\/?]+)/);
          if (idMatch && idMatch[1]) {
            publicProfileUrl = `https://www.linkedin.com/in/${idMatch[1]}`;
          }
        }

        const key = `${name}|${position}|${company}`;
        if (!this.leads.has(key)) {
          this.leads.set(key, { name, position, company, publicProfileUrl });
        }
      } catch (e) {}
    });
  },

  start() {
    if (this.running) return;
    this.running = true;

    this.interval = setInterval(() => {
      this.extractVisible();
      window.scrollBy(0, 2000);
      console.log('Captured:', this.leads.size);
    }, 2000);

    console.log('Scraper started');
  },

  stop() {
    clearInterval(this.interval);
    this.running = false;
    console.log('Scraper stopped. Total:', this.leads.size);
  },

  exportCSV() {
    const rows = [['Name', 'Position', 'Company', 'PublicProfileURL']];

    for (const lead of this.leads.values()) {
      rows.push([
        `"${lead.name.replace(/"/g, '""')}"`,
        `"${lead.position.replace(/"/g, '""')}"`,
        `"${lead.company.replace(/"/g, '""')}"`,
        `"${lead.publicProfileUrl}"`
      ]);
    }

    const csvContent = rows.map(r => r.join(',')).join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);

    const a = document.createElement('a');
    a.href = url;
    a.download = 'linkedin_sales_navigator_leads.csv';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);

    console.log('CSV exported:', this.leads.size, 'leads');
  }
};