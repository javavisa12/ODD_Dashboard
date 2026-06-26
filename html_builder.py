# html_builder.py
import data

def _build_kpi_cards():
    html = ""
    for card in data.KPI_CARDS:
        html += f"""
        <div class="kpi-card" style="background-color: {card['color']};">
            <div class="kpi-title">{card['title']}</div>
            <div class="kpi-count">{card['count']}</div>
            <div class="kpi-stats">Today: {card['today']}<br>May: {card['may']}<br>2026: {card['year']}</div>
        </div>
        """
    return html

def _build_status_rows():
    html = ""
    for item in data.STATUS_DATA:
        html += f"""
        <tr>
            <td><span style="color:{item['color']}; margin-right: 8px;">●</span>{item['status']}</td>
            <td style="text-align: right;">{item['count']:,}</td>
            <td style="text-align: right; color: #7f8c8d;">{item['pct']}%</td>
        </tr>
        """
    return html

def _build_status_bars():
    html = ""
    for item in data.STATUS_DATA:
        html += f"""
        <div style="display: flex; align-items: center; margin-bottom: 15px;">
            <div style="width: 150px; text-align: right; padding-right: 15px; font-weight: bold; color: #333;">{item['status']}</div>
            <div style="flex-grow: 1; background: #f0f0f0; height: 35px; border: 1px solid #ccc;">
                <div style="background-color: {item['color']}; width: {item['pct']}%; height: 100%;"></div>
            </div>
            <div style="width: 60px; padding-left: 10px; font-weight: bold; color: #333;">{item['count']:,}</div>
        </div>
        """
    return html

def _build_stacked_bars():
    html = ""
    for row in data.MONTHLY_STACKED_DATA:
        tot = row['total'] if row['total'] > 0 else 1
        p_acc = (row['accept']/tot)*100
        p_rev = (row['review']/tot)*100
        p_rej = (row['reject']/tot)*100
        p_app = (row['approve']/tot)*100
        p_man = (row['manager']/tot)*100

        l_acc = row['accept'] if p_acc > 4 else ""
        l_rev = row['review'] if p_rev > 4 else ""
        l_rej = row['reject'] if p_rej > 4 else ""
        l_app = row['approve'] if p_app > 4 else ""
        l_man = row['manager'] if p_man > 4 else ""

        html += f"""
        <div class="stacked-row">
            <div class="stacked-label">{row['month']}</div>
            <div class="stacked-bar-container">
                <div class="stacked-segment" style="width: {p_acc}%; background-color: #2ecc71;" title="Accept: {row['accept']}">{l_acc}</div>
                <div class="stacked-segment" style="width: {p_rev}%; background-color: #3498db;" title="Review: {row['review']}">{l_rev}</div>
                <div class="stacked-segment" style="width: {p_rej}%; background-color: #e74c3c;" title="Reject: {row['reject']}">{l_rej}</div>
                <div class="stacked-segment" style="width: {p_app}%; background-color: #f39c12;" title="Approve: {row['approve']}">{l_app}</div>
                <div class="stacked-segment" style="width: {p_man}%; background-color: #9b59b6;" title="Manager: {row['manager']}">{l_man}</div>
            </div>
            <div class="stacked-total">{row['total']}</div>
        </div>
        """
    return html

def _build_monthly_table_rows():
    html = ""
    for row in data.MONTHLY_TABLE_DATA:
        html += f"""
        <tr>
            <td rowspan="4" style="vertical-align: top; font-weight: bold; color: #8b5cf6; border-bottom: 3px solid #ccc;">Entity</td>
            <td rowspan="4" style="vertical-align: top; font-weight: bold; border-bottom: 3px solid #ccc;">{row['month']}</td>
            <td style="color: #2ecc71; font-weight: bold;">Low</td>
            <td style="background-color: #2ecc71; color: white; text-align: center;">{row['low'][0]}</td>
            <td style="text-align: center; color: #777;">{row['low'][1]}</td>
            <td style="text-align: center; color: #777;">{row['low'][2]}</td>
            <td style="text-align: center; font-weight: bold;">{row['low'][3]}</td>
        </tr>
        <tr>
            <td style="color: #f39c12; font-weight: bold;">Medium</td>
            <td style="background-color: #f39c12; color: white; text-align: center;">{row['med'][0]}</td>
            <td style="background-color: #f39c12; color: white; text-align: center;">{row['med'][1]}</td>
            <td style="text-align: center; color: #777;">{row['med'][2]}</td>
            <td style="text-align: center; font-weight: bold;">{row['med'][3]}</td>
        </tr>
        <tr>
            <td style="color: #e74c3c; font-weight: bold;">High</td>
            <td style="background-color: #e74c3c; color: white; text-align: center;">{row['high'][0]}</td>
            <td style="background-color: #e74c3c; color: white; text-align: center;">{row['high'][1]}</td>
            <td style="text-align: center; color: #777;">{row['high'][2]}</td>
            <td style="text-align: center; font-weight: bold;">{row['high'][3]}</td>
        </tr>
        <tr style="background-color: #f8f9fa; font-weight: bold; border-bottom: 3px solid #ccc;">
            <td>Subtotal</td>
            <td style="text-align: center;">{row['sub'][0]}</td>
            <td style="text-align: center;">{row['sub'][1]}</td>
            <td style="text-align: center;">{row['sub'][2]}</td>
            <td style="text-align: center;">{row['sub'][3]}</td>
        </tr>
        """
    return html

def _build_branch_rows():
    html = ""
    for b in data.BRANCH_DATA:
        html += f"""
        <tr>
            <td style="font-weight: bold; color: #2c3e50;">{b['branch']}</td>
            <td style="text-align: right;">{b['pending']:,}</td>
            <td style="text-align: right;">{b['approved']:,}</td>
            <td style="text-align: right;">{b['rejected']:,}</td>
            <td style="text-align: right; font-weight: bold;">{b['total']:,}</td>
            <td>
                <div style="width: 100%; background: #eee; height: 12px; border-radius: 6px; overflow: hidden;">
                    <div style="width: {b['pct']}%; background: #3498db; height: 100%;"></div>
                </div>
            </td>
        </tr>
        """
    return html

def render_full_dashboard():
    kpi_html = _build_kpi_cards()
    status_rows = _build_status_rows()
    bars_html = _build_status_bars()
    stacked_html = _build_stacked_bars()
    monthly_rows = _build_monthly_table_rows()
    branch_rows = _build_branch_rows()

    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>ODD Dashboard</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; color: #333333; margin: 0; padding-top: 70px; }}
            
            /* TABS NAVIGATION */
            nav {{
                position: fixed; top: 0; width: 100%;
                background: #ffffff; border-bottom: 3px solid #3498db;
                padding: 0 40px; z-index: 1000;
                display: flex; align-items: center;
                box-sizing: border-box; box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                height: 70px;
            }}
            .brand {{ font-size: 1.5rem; font-weight: bold; color: #2c3e50; margin-right: 40px; min-width: max-content; }}
            .brand span {{ color: #e74c3c; }}
            
            .tab-container {{ display: flex; height: 100%; flex-grow: 1; }}
            .tab-btn {{
                background: none; border: none; outline: none; cursor: pointer;
                padding: 0 20px; font-size: 0.95rem; font-weight: bold; color: #7f8c8d;
                transition: all 0.2s; border-bottom: 4px solid transparent;
                height: 100%;
            }}
            .tab-btn:hover {{ color: #3498db; background: #f9f9f9; }}
            .tab-btn.active {{ color: #2c3e50; border-bottom: 4px solid #3498db; background: #f4f7f6; }}

            /* TAB CONTENT */
            .tab-pane {{ display: none; padding-top: 20px; animation: fadeEffect 0.5s; }}
            .tab-pane.active {{ display: block; }}
            @keyframes fadeEffect {{ from {{opacity: 0;}} to {{opacity: 1;}} }}

            section {{ max-width: 1100px; margin: 0 auto 40px auto; background: transparent; padding: 0 20px; }}

            /* Content Styles */
            .outstanding-banner {{ background-color: #c0392b; color: white; text-align: center; padding: 35px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
            .outstanding-banner h3 {{ margin: 0; font-size: 1.1rem; font-weight: 500; letter-spacing: 1px; text-transform: uppercase; color: #f9ca24; }}
            .outstanding-banner .big-num {{ font-size: 4.5rem; font-weight: bold; margin: 10px 0; }}
            
            .grand-total-container {{ display: flex; justify-content: center; margin-top: 0; margin-bottom: 40px; }}
            .grand-total-box {{ background-color: #2c3e50; color: white; text-align: center; width: 160px; padding: 20px; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.2); }}

            .kpi-grid {{ display: flex; flex-wrap: wrap; gap: 15px; justify-content: center; padding-bottom: 20px; }}
            .kpi-card {{ color: white; padding: 20px; border-radius: 8px; text-align: center; width: 160px; flex-grow: 1; max-width: 200px; box-shadow: 0 4px 6px rgba(0,0,0,0.15); transition: transform 0.2s; }}
            .kpi-title {{ font-weight: 700; font-size: 0.85rem; margin-bottom: 10px; text-transform: uppercase; }}
            .kpi-count {{ font-size: 2.8rem; font-weight: bold; margin-bottom: 15px; }}
            .kpi-stats {{ font-size: 0.85rem; line-height: 1.5; background: rgba(0,0,0,0.1); padding: 10px; border-radius: 5px; }}

            .section-title {{ border-left: 5px solid #3498db; padding-left: 15px; color: #2c3e50; margin-bottom: 20px; font-size: 1.4rem; }}
            
            table {{ width: 100%; border-collapse: collapse; font-size: 0.95rem; background: #fff; box-shadow: 0 4px 6px rgba(0,0,0,0.05); border-radius: 8px; overflow: hidden; margin-bottom: 40px; }}
            th, td {{ border: 1px solid #e0e0e0; padding: 12px 15px; text-align: left; }}
            th {{ background-color: #34495e; color: white; font-weight: 600; }}
            
            .status-table th {{ background-color: #2c3e50; border-color: #2c3e50; }}
            .status-table td {{ border-color: #f0f0f0; padding: 15px; }}

            .content-block {{ background: #fff; padding: 30px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 40px; border: 1px solid #e0e0e0; }}
            .chart-title {{ font-weight: bold; font-size: 1.2rem; margin-bottom: 25px; color: #2c3e50; border-bottom: 2px solid #3498db; display: inline-block; padding-bottom: 5px; }}
            
            .stacked-row {{ display: flex; align-items: center; margin-bottom: 15px; }}
            .stacked-label {{ width: 85px; font-size: 0.9rem; color: #555; font-weight: 500; }}
            .stacked-bar-container {{ flex-grow: 1; height: 38px; display: flex; background: #f9f9f9; margin: 0 15px; }}
            .stacked-segment {{ height: 100%; display: flex; align-items: center; justify-content: center; color: white; font-size: 0.85rem; font-weight: bold; border-right: 1.5px solid white; box-sizing: border-box; overflow: hidden; }}
            .stacked-segment:last-child {{ border-right: none; }}
            .stacked-total {{ width: 35px; text-align: left; font-weight: bold; font-size: 0.95rem; color: #2c3e50; }}
            
            .legend {{ display: flex; justify-content: center; gap: 20px; margin-top: 25px; font-size: 0.9rem; flex-wrap: wrap; }}
            .legend-item {{ display: flex; align-items: center; gap: 8px; color: #555; font-weight: 500; }}
            .legend-color {{ width: 20px; height: 12px; border-radius: 2px; }}

            .overlay-legend {{ position: absolute; top: 80px; left: 55px; background: rgba(255,255,255,0.9); border: 1px solid #ddd; padding: 10px; font-size: 0.8rem; z-index: 5; }}
            .overlay-legend div {{ display: flex; align-items: center; gap: 8px; margin-bottom: 5px; }}
            .overlay-legend .box {{ width: 15px; height: 10px; border-radius: 2px; }}
            .overlay-legend .line {{ width: 15px; height: 3px; background: #3498db; position: relative; }}
            .overlay-legend .line::after {{ content: ''; position: absolute; top: -3px; left: 3px; width: 8px; height: 8px; border-radius: 50%; background: #3498db; }}
        </style>
    </head>
    <body>

        <nav>
            <div class="brand"><span>●</span> ODD Dashboard</div>
            <div class="tab-container">
                <button class="tab-btn active" onclick="openTab(event, 'tab-sum')">1. Summary</button>
                <button class="tab-btn" onclick="openTab(event, 'tab-status')">2. ODD Status</button>
                <button class="tab-btn" onclick="openTab(event, 'tab-trends')">3. Trend + Acc.</button>
                <button class="tab-btn" onclick="openTab(event, 'tab-breakdown')">4. Monthly Breakdown</button>
                <button class="tab-btn" onclick="openTab(event, 'tab-table')">5. Monthly Table</button>
                <button class="tab-btn" onclick="openTab(event, 'tab-branch')">6. Monthly Branch</button>
            </div>
        </nav>

        <div id="tab-sum" class="tab-pane active">
            <section>
                <div style="font-size: 0.95rem; color: #666; margin-bottom: 20px; text-align: right;">
                    Report generated: <strong>2026-05-03 00:00</strong> | Data period: <strong>Jan 01, 2023 - May 03, 2026</strong>
                </div>
                <div class="outstanding-banner">
                    <h3>⚠️ Total Outstanding As At Today — May 03, 2026</h3>
                    <div class="big-num">{data.OUTSTANDING_TOTAL:,}</div>
                    <div style="font-size: 1rem; opacity: 0.9;">(Pending Review + Pending Approve + Pending Manager) out of {data.GRAND_TOTAL:,} total ODD</div>
                </div>
                <div class="grand-total-container">
                    <div class="grand-total-box">
                        <div style="font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 5px;">Grand Total</div>
                        <div style="font-size: 2.2rem; font-weight: bold;">{data.GRAND_TOTAL:,}</div>
                    </div>
                </div>
                <div class="kpi-grid">
                    {kpi_html}
                </div>
            </section>
        </div>

        <div id="tab-status" class="tab-pane">
            <section>
                <h3 class="section-title">ODD Status Distribution</h3>
                <table class="status-table">
                    <thead>
                        <tr>
                            <th>Status</th>
                            <th style="text-align: right;">Count</th>
                            <th style="text-align: right;">%</th>
                        </tr>
                    </thead>
                    <tbody>
                        {status_rows}
                        <tr style="background-color: #f4f6f7; font-weight: bold; border-top: 2px solid #e0e0e0;">
                            <td>Grand Total</td>
                            <td style="text-align: right; color: #2c3e50;">{data.GRAND_TOTAL:,}</td>
                            <td style="text-align: right; color: #2c3e50;">100%</td>
                        </tr>
                    </tbody>
                </table>

                <div class="content-block">
                    <div class="chart-title">ODD Count by Status</div>
                    {bars_html}
                </div>
            </section>
        </div>

        <div id="tab-trends" class="tab-pane">
            <section>
                <div class="content-block" style="position: relative; text-align: center;">
                    <div class="chart-title" style="position: absolute; top: 20px; left: 30px;">Daily Trend</div>
                    <div class="overlay-legend">
                        <div><div class="line"></div> PENDING REVIEW</div>
                        <div><div class="box" style="background: #2ecc71;"></div> CLOSE ACCEPT</div>
                        <div><div class="box" style="background: #e74c3c;"></div> CLOSE REJECT</div>
                    </div>
                    <canvas id="dailyTrendCanvas" width="1000" height="400" style="max-width: 100%; height: auto; margin-top: 50px;"></canvas>
                </div>

                <div class="content-block" style="text-align: center;">
                    <div class="chart-title" style="display: block; border-bottom: none;">Accumulated Pending ODD — Last 30 Days</div>
                    <canvas id="lineChart" width="1000" height="400" style="max-width: 100%; height: auto;"></canvas>
                </div>
            </section>
        </div>

        <div id="tab-breakdown" class="tab-pane">
            <section>
                <div class="content-block">
                    <div class="chart-title">Monthly Breakdown by Status (2023 - 2026)</div>
                    <div class="scrollable-stack">
                        {stacked_html}
                    </div>
                    <div class="legend">
                        <div class="legend-item"><div class="legend-color" style="background:#2ecc71;"></div>CLOSE ACCEPT</div>
                        <div class="legend-item"><div class="legend-color" style="background:#f39c12;"></div>PENDING APPROVE</div>
                        <div class="legend-item"><div class="legend-color" style="background:#3498db;"></div>PENDING REVIEW</div>
                        <div class="legend-item"><div class="legend-color" style="background:#9b59b6;"></div>PENDING MANAGER</div>
                        <div class="legend-item"><div class="legend-color" style="background:#e74c3c;"></div>CLOSE REJECT</div>
                    </div>
                </div>
            </section>
        </div>

        <div id="tab-table" class="tab-pane">
            <section>
                <h3 class="section-title">Pending ODD by Creation Month (2023 - 2024 Detail)</h3>
                <div style="overflow-x: auto; max-height: 800px; overflow-y: auto;">
                    <table>
                        <thead>
                            <tr style="position: sticky; top: 0; z-index: 10;">
                                <th>Category</th>
                                <th>Month</th>
                                <th>Risk</th>
                                <th style="background-color: #3498db; text-align: center; border-color: #2980b9;">Pending Review</th>
                                <th style="background-color: #f39c12; text-align: center; border-color: #e67e22;">Pending Approve</th>
                                <th style="background-color: #9b59b6; text-align: center; border-color: #8e44ad;">Pending Manager</th>
                                <th style="text-align: center;">Total</th>
                            </tr>
                        </thead>
                        <tbody>{monthly_rows}</tbody>
                    </table>
                </div>
            </section>
        </div>

        <div id="tab-branch" class="tab-pane">
            <section>
                <h3 class="section-title">Monthly Volume by Branch</h3>
                <div class="content-block" style="padding: 0; border: none; box-shadow: none; background: transparent;">
                    <table>
                        <thead>
                            <tr>
                                <th style="background-color: #2c3e50;">Branch Name</th>
                                <th style="background-color: #2c3e50; text-align: right;">Pending</th>
                                <th style="background-color: #2c3e50; text-align: right;">Approved</th>
                                <th style="background-color: #2c3e50; text-align: right;">Rejected</th>
                                <th style="background-color: #2c3e50; text-align: right;">Total Volume</th>
                                <th style="background-color: #2c3e50; width: 25%;">System Load (%)</th>
                            </tr>
                        </thead>
                        <tbody>
                            {branch_rows}
                        </tbody>
                    </table>
                </div>
            </section>
        </div>

        <script>
            let chartsDrawn = false;

            function openTab(evt, tabId) {{
                let tabPanes = document.getElementsByClassName("tab-pane");
                for (let i = 0; i < tabPanes.length; i++) {{
                    tabPanes[i].classList.remove("active");
                }}
                
                let tabBtns = document.getElementsByClassName("tab-btn");
                for (let i = 0; i < tabBtns.length; i++) {{
                    tabBtns[i].classList.remove("active");
                }}

                document.getElementById(tabId).classList.add("active");
                evt.currentTarget.classList.add("active");

                if (tabId === 'tab-trends' && !chartsDrawn) {{
                    renderCanvasCharts();
                    chartsDrawn = true;
                }}
            }}

            function renderCanvasCharts() {{
                const ctxLine = document.getElementById('lineChart').getContext('2d');
                const lineData = [
                    {{ date: "04 Apr", val: 3153 }}, {{ date: "09 Apr", val: 3166 }}, {{ date: "14 Apr", val: 3175 }},
                    {{ date: "19 Apr", val: 3185 }}, {{ date: "24 Apr", val: 3196 }}, {{ date: "29 Apr", val: 3209 }},
                    {{ date: "03 May", val: 3219 }}
                ];
                drawAccumulatedLineChart(ctxLine, lineData);

                const ctxDaily = document.getElementById('dailyTrendCanvas').getContext('2d');
                drawDailyTrendChart(ctxDaily);
            }}

            function drawAccumulatedLineChart(ctx, data) {{
                const canvas = ctx.canvas;
                const padding = 60; const minVal = 3140; const maxVal = 3230;
                const graphWidth = canvas.width - (padding * 2);
                const graphHeight = canvas.height - (padding * 2);
                const getY = (val) => canvas.height - padding - ((val - minVal) / (maxVal - minVal) * graphHeight);
                const getX = (i) => padding + (i * (graphWidth / (data.length - 1)));

                ctx.clearRect(0, 0, canvas.width, canvas.height);
                ctx.strokeStyle = '#f0f0f0'; ctx.lineWidth = 1; ctx.font = '13px Arial'; ctx.fillStyle = '#7f8c8d'; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';

                for(let i = minVal; i <= maxVal; i += 10) {{
                    let y = getY(i);
                    ctx.beginPath(); ctx.moveTo(padding, y); ctx.lineTo(canvas.width - padding + 20, y); ctx.stroke();
                    ctx.fillText(i.toLocaleString(), padding - 15, y);
                }}

                ctx.textAlign = 'center'; ctx.textBaseline = 'top';
                data.forEach((point, i) => ctx.fillText(point.date + " '26", getX(i), canvas.height - padding + 15));

                ctx.beginPath(); ctx.strokeStyle = '#3498db'; ctx.lineWidth = 4; ctx.lineJoin = 'round';
                data.forEach((point, i) => i === 0 ? ctx.moveTo(getX(i), getY(point.val)) : ctx.lineTo(getX(i), getY(point.val)));
                ctx.stroke();

                data.forEach((point, i) => {{
                    let x = getX(i), y = getY(point.val);
                    ctx.beginPath(); ctx.fillStyle = '#ffffff'; ctx.strokeStyle = '#3498db'; ctx.lineWidth = 3; ctx.arc(x, y, 6, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
                    ctx.font = 'bold 13px Arial'; ctx.fillStyle = '#2980b9'; ctx.fillText(point.val.toLocaleString(), x, y - 25);
                }});
            }}

            function drawDailyTrendChart(ctx) {{
                const canvas = ctx.canvas;
                const dates = ['29 Jun', '30 Jun', '01 Jul', '02 Jul', '03 Jul', '04 Jul', '05 Jul', '06 Jul', '07 Jul', '08 Jul', '09 Jul', '10 Jul', '11 Jul', '12 Jul', '13 Jul', '14 Jul', '15 Jul', '16 Jul', '17 Jul', '18 Jul', '19 Jul', '20 Jul', '21 Jul', '22 Jul', '23 Jul', '24 Jul', '25 Jul', '26 Jul', '27 Jul', '28 Jul'];
                const data = dates.map(d => ({{ date: d, accept: 0, reject: 0, review: 0 }}));
                
                data[0].reject = 1; data[4].accept = 1; data[12].reject = 1; data[17].reject = 1; 
                data[18].reject = 1; data[21].accept = 1; data[29].reject = 1; 

                const padTop = 40; const padBot = 80; const padLeft = 60; const padRight = 30;
                const gWidth = canvas.width - padLeft - padRight;
                const gHeight = canvas.height - padTop - padBot;
                const maxVal = 1; 
                const getY = (val) => canvas.height - padBot - ((val / maxVal) * gHeight);
                const getX = (i) => padLeft + (i * (gWidth / (data.length - 1)));

                ctx.strokeStyle = '#f0f0f0'; ctx.lineWidth = 1; ctx.font = '12px Arial'; ctx.fillStyle = '#7f8c8d'; ctx.textAlign = 'right'; ctx.textBaseline = 'middle';
                [0, 1].forEach(val => {{
                    let y = getY(val);
                    ctx.beginPath(); ctx.moveTo(padLeft, y); ctx.lineTo(canvas.width - padRight, y); ctx.stroke();
                    ctx.fillText(val, padLeft - 15, y);
                }});

                ctx.textAlign = 'center';
                ctx.fillText("Date", padLeft + (gWidth / 2), canvas.height - 15);

                const barWidth = 16;
                ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = 'bold 10px Arial';

                data.forEach((point, i) => {{
                    let x = getX(i);
                    ctx.save();
                    ctx.translate(x, canvas.height - padBot + 15);
                    ctx.rotate(-Math.PI / 4); 
                    ctx.fillStyle = '#555'; ctx.textAlign = 'right';
                    ctx.fillText(point.date + " '26", 0, 0);
                    ctx.restore();

                    if (point.accept > 0 || point.reject > 0) {{
                        let isAccept = point.accept > 0;
                        ctx.fillStyle = isAccept ? '#2ecc71' : '#e74c3c';
                        ctx.fillRect(x - (barWidth/2), getY(1), barWidth, gHeight);
                        ctx.fillStyle = '#ffffff';
                        ctx.fillText("1", x, getY(0.5));
                    }}
                }});

                ctx.beginPath(); ctx.strokeStyle = '#3498db'; ctx.lineWidth = 2;
                data.forEach((point, i) => i === 0 ? ctx.moveTo(getX(i), getY(point.review)) : ctx.lineTo(getX(i), getY(point.review)));
                ctx.stroke();

                data.forEach((point, i) => {{
                    ctx.beginPath(); ctx.fillStyle = '#3498db';
                    ctx.arc(getX(i), getY(point.review), 3, 0, Math.PI * 2);
                    ctx.fill();
                }});
            }}
        </script>
    </body>
    </html>
    """
    return html_content