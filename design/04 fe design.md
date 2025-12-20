## 9. Phase 7: Dashboard Frontend

### 9.1 Tasks

#### 9.1.1 HTML Structure
```
Task: Create dashboard HTML templates
Priority: P0
Duration: 4 hours

Files to create:
- dashboard/templates/base.html
- dashboard/templates/index.html
- dashboard/templates/partials/*.html

Key sections:
1. Status bar (mode, developmental stage, heartbeat)
2. Genesis panel (read-only birth info)
3. Humors gauges (live animated)
4. Drives bars (with threshold markers)
5. Temperament sliders (adjustable)
6. Inner dialog stream
7. Pending impulses list
8. Expression vector display
9. Dream log
10. Stimulus simulator
11. Event log
```

#### 9.1.2 CSS Styling
```
Task: Style the dashboard
Priority: P1
Duration: 4 hours

Files:
- dashboard/static/css/main.css
- dashboard/static/css/gauges.css
- dashboard/static/css/controls.css

Design guidelines:
- Dark theme (easier on eyes for monitoring)
- Accent colors for humor types:
  - Sanguine: warm yellow/gold
  - Choleric: red/orange
  - Melancholic: blue/purple
  - Phlegmatic: green/teal
- Smooth animations for state changes
- Responsive layout
- Clear visual hierarchy
```

#### 9.1.3 JavaScript Implementation
```
Task: Implement frontend JavaScript
Priority: P0
Duration: 8 hours

Files:
- dashboard/static/js/app.js (main entry)
- dashboard/static/js/websocket.js (WebSocket client)
- dashboard/static/js/state.js (state management)
- dashboard/static/js/gauges.js (humor gauge rendering)
- dashboard/static/js/charts.js (history charts with Chart.js)
- dashboard/static/js/controls.js (slider/button handlers)

Key functionality:
1. WebSocket connection with reconnection logic
2. Real-time gauge updates
3. Humor history charts
4. Temperament slider controls with debounced saves
5. Stimulus simulator with type/intensity inputs
6. Inner dialog auto-scroll
7. Impulse action buttons (execute/suppress)
8. Event log filtering
```

### 9.2 Phase 7 Deliverables

- [ ] Complete HTML structure
- [ ] Styled dashboard
- [ ] Real-time humor gauges
- [ ] History charts working
- [ ] Temperament controls functional
- [ ] Stimulus simulator working
- [ ] WebSocket integration complete
- [ ] All UI elements responsive