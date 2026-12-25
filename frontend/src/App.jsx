
import { useEffect, useState } from "react";
import "./App.css";

const API = (import.meta.env.VITE_API_URL || "https://krikbuzz-backend-h677.onrender.com").replace(/\/$/, "");
const WS = API.replace(/^http/, "ws");
const MATCH_ID = "demo2";

function App() {
  const [activeTab, setActiveTab] = useState("Live");
  const [match, setMatch] = useState(null);

  const [score, setScore] = useState({
    runs: 0,
    wickets: 0,
    legalBalls: 0,
  });

  const [commentary, setCommentary] = useState("Connecting to live match...");
  const [connection, setConnection] = useState("Connecting");
  const [loading, setLoading] = useState(true);

  const [token, setToken] = useState(
    () => localStorage.getItem("krikbuzz_token") || ""
  );

  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem("krikbuzz_user") || "null");
    } catch {
      return null;
    }
  });

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loginMessage, setLoginMessage] = useState("");
  const [predictionMessage, setPredictionMessage] = useState("");
  const [selectedBucket, setSelectedBucket] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [leaderboard, setLeaderboard] = useState([]);

  const [adminMessage, setAdminMessage] = useState("");
  const [updatingStatus, setUpdatingStatus] = useState(false);

  const isAdmin = user?.role === "admin";
  const matchStatus = match?.status || "loading";

  const statusLabels = {
    live: "LIVE",
    paused: "PAUSED",
    finished: "FINISHED",
    loading: "LOADING",
  };

  async function fetchLatestMatch() {
    const response = await fetch(`${API}/api/matches`);

    if (!response.ok) {
      throw new Error("Could not refresh match information");
    }

    const data = await response.json();
    const matches = Array.isArray(data) ? data : data.matches || [];

    const latestMatch = matches.find(
      (item) => String(item.id) === MATCH_ID
    );

    if (!latestMatch) {
      throw new Error("Demo match not found");
    }

    return latestMatch;
  }

  function updateScoreFromMatch(latestMatch) {
    setScore({
      runs: latestMatch.total_runs || 0,
      wickets: latestMatch.wickets || 0,
      legalBalls: latestMatch.legal_balls || 0,
    });
  }

  // Connect to the live match and receive ball-by-ball updates.
  useEffect(() => {
    let socket;
    let reconnectTimer;
    let cancelled = false;
    let latestSeq = 0;

    async function connectLiveMatch() {
      try {
        const latestMatch = await fetchLatestMatch();

        if (cancelled) return;

        setMatch(latestMatch);
        updateScoreFromMatch(latestMatch);

        const ballsResponse = await fetch(
          `${API}/api/matches/${MATCH_ID}/balls?since=0`
        );

        if (!ballsResponse.ok) {
          throw new Error("Could not load ball history");
        }

        const ballsData = await ballsResponse.json();
        const balls = ballsData.balls || [];

        latestSeq = balls.reduce(
          (latest, ball) => Math.max(latest, ball.seq),
          0
        );

        if (balls.length > 0) {
          setCommentary(
            balls[balls.length - 1].commentary ||
              "Waiting for the next delivery..."
          );
        }

        if (cancelled) return;

        setLoading(false);
        openWebSocket();
      } catch (error) {
        console.error("Match connection error:", error);
        setConnection("Disconnected");
        setCommentary(error.message);
        setLoading(false);
      }
    }

    function openWebSocket() {
      if (cancelled) return;

      socket = new WebSocket(
        `${WS}/ws?matchId=${MATCH_ID}&since=${latestSeq}`
      );

      socket.onopen = () => {
        setConnection("Connected");
      };

      socket.onmessage = (event) => {
        const ball = JSON.parse(event.data);

        if (ball.type !== "ball" || ball.seq <= latestSeq) return;

        latestSeq = ball.seq;

        setScore((previous) => ({
          runs: previous.runs + ball.total_runs,
          wickets: previous.wickets + (ball.wicket ? 1 : 0),
          legalBalls:
            previous.legalBalls + (ball.legal_delivery ? 1 : 0),
        }));

        setMatch((previous) => {
          if (!previous) return previous;

          return {
            ...previous,
            total_runs:
              (previous.total_runs || 0) + ball.total_runs,
            wickets:
              (previous.wickets || 0) + (ball.wicket ? 1 : 0),
            legal_balls:
              (previous.legal_balls || 0) +
              (ball.legal_delivery ? 1 : 0),
          };
        });

        setCommentary(
          ball.commentary || "A new delivery has arrived."
        );
      };

      socket.onclose = () => {
        setConnection("Disconnected");

        if (!cancelled) {
          reconnectTimer = setTimeout(openWebSocket, 3000);
        }
      };

      socket.onerror = () => {
        setConnection("Connection error");
      };
    }

    connectLiveMatch();

    return () => {
      cancelled = true;
      clearTimeout(reconnectTimer);

      if (socket) {
        socket.onclose = null;
        socket.close();
      }
    };
  }, []);

  // Refresh match status and score from the backend.
  useEffect(() => {
    async function refreshMatch() {
      try {
        const latestMatch = await fetchLatestMatch();
        setMatch(latestMatch);
        updateScoreFromMatch(latestMatch);
      } catch (error) {
        console.error("Match refresh error:", error);
      }
    }

    const interval = setInterval(refreshMatch, 4000);

    return () => clearInterval(interval);
  }, []);

  async function handleLogin(event) {
    event.preventDefault();
    setLoginMessage("Signing in...");

    try {
      const response = await fetch(`${API}/api/auth/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Login failed");
      }

      localStorage.setItem("krikbuzz_token", data.token);
      localStorage.setItem("krikbuzz_user", JSON.stringify(data.user));

      setToken(data.token);
      setUser(data.user);
      setPassword("");

      setLoginMessage(`Welcome, ${data.user.name}!`);
      setAdminMessage("");
    } catch (error) {
      setLoginMessage(error.message);
    }
  }

  function handleLogout() {
    localStorage.removeItem("krikbuzz_token");
    localStorage.removeItem("krikbuzz_user");

    setToken("");
    setUser(null);

    setLoginMessage("You have logged out.");
    setPredictionMessage("");
    setSelectedBucket("");
    setAdminMessage("");
  }

  // Admin-only match status controls.
  async function updateMatchStatus(newStatus) {
    if (!token || !isAdmin) {
      setAdminMessage("Administrator login is required.");
      return;
    }

    if (newStatus === "finished") {
      const confirmed = window.confirm(
        "Are you sure you want to finish this match? A finished match cannot be restarted."
      );

      if (!confirmed) return;
    }

    setUpdatingStatus(true);
    setAdminMessage("Updating match status...");

    try {
      const response = await fetch(
        `${API}/api/matches/${MATCH_ID}/status`,
        {
          method: "PATCH",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ status: newStatus }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not update match status");
      }

      const latestMatch = await fetchLatestMatch();

      setMatch(latestMatch);
      updateScoreFromMatch(latestMatch);

      setAdminMessage(
        `Match status successfully changed to ${newStatus.toUpperCase()}.`
      );
    } catch (error) {
      setAdminMessage(error.message);
    } finally {
      setUpdatingStatus(false);
    }
  }

  async function submitPrediction() {
    if (isAdmin) {
      setPredictionMessage("Administrator accounts cannot submit fan predictions.");
      return;
    }

    if (!token || !user) {
      setPredictionMessage(
        "Please log in before submitting a prediction."
      );
      return;
    }

    if (!selectedBucket) {
      setPredictionMessage("Please select a score range.");
      return;
    }

    setSubmitting(true);
    setPredictionMessage("Refreshing match information...");

    try {
      const latestMatch = await fetchLatestMatch();

      setMatch(latestMatch);
      updateScoreFromMatch(latestMatch);

      if (latestMatch.status !== "live") {
        throw new Error("Predictions are available only during a live match.");
      }

      const latestInnings = latestMatch.current_innings;
      const latestLegalBalls = latestMatch.legal_balls || 0;
      const upcomingOver = Math.floor(latestLegalBalls / 6) + 1;

      setPredictionMessage(
        `Submitting prediction for over ${upcomingOver}...`
      );

      const response = await fetch(
        `${API}/api/matches/${MATCH_ID}/predictions`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            innings: latestInnings,
            over: upcomingOver,
            bucket: selectedBucket,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not submit prediction");
      }

      setPredictionMessage(
        data.message || "Prediction submitted successfully!"
      );

      setSelectedBucket("");
      await loadLeaderboard();
    } catch (error) {
      setPredictionMessage(error.message);
    } finally {
      setSubmitting(false);
    }
  }

  async function loadLeaderboard() {
    try {
      const response = await fetch(
        `${API}/api/matches/${MATCH_ID}/leaderboard`
      );

      if (!response.ok) {
        throw new Error("Leaderboard unavailable");
      }

      const data = await response.json();
      setLeaderboard(data.leaderboard || []);
    } catch (error) {
      console.error("Leaderboard error:", error);
    }
  }

  // Automatically refresh leaderboard every 5 seconds.
  useEffect(() => {
    loadLeaderboard();

    const interval = setInterval(() => {
      loadLeaderboard();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const overs = `${Math.floor(score.legalBalls / 6)}.${
    score.legalBalls % 6
  }`;

  const runRate =
    score.legalBalls > 0
      ? ((score.runs * 6) / score.legalBalls).toFixed(2)
      : "0.00";

  const upcomingOver =
    Math.floor((match?.legal_balls ?? score.legalBalls) / 6) + 1;

  function goToSection(tab) {
    setActiveTab(tab);

    const sectionIds = {
      Live: "live-match",
      Matches: "live-match",
      Predictions: "predictions",
      Leaderboard: "leaderboard",
    };

    document.getElementById(sectionIds[tab])?.scrollIntoView({
      behavior: "smooth",
    });
  }

  const navigationTabs = isAdmin
    ? ["Live", "Matches", "Leaderboard"]
    : ["Live", "Matches", "Predictions", "Leaderboard"];

  return (
    <div className="app">
      <header className="navbar">
        <div className="logo">
          🏏 Krik<span>buzz</span>
        </div>

        <nav>
          {navigationTabs.map((tab) => (
            <button
              key={tab}
              className={
                activeTab === tab ? "nav-link active" : "nav-link"
              }
              onClick={() => goToSection(tab)}
            >
              {tab}
            </button>
          ))}
        </nav>

        {user ? (
          <button className="login-btn" onClick={handleLogout}>
            Logout
          </button>
        ) : (
          <button
            className="login-btn"
            onClick={() =>
              document.getElementById("login")?.scrollIntoView({
                behavior: "smooth",
              })
            }
          >
            Login
          </button>
        )}
      </header>

      <main className="container">
        <section className="hero">
          <div>
            <span className="live-label">
              ● {statusLabels[matchStatus] || "MATCH CENTRE"} MATCH CENTRE
            </span>

            <h1>
              Every Ball.
              <br />
              <span>Every Moment.</span>
            </h1>

            <p>
              Experience cricket in real time with live scores,
              AI commentary and fan predictions.
            </p>

            <button
              className="primary-btn"
              onClick={() => goToSection("Live")}
            >
              Explore Live Match
            </button>
          </div>

          <div className="hero-icon">🏏</div>
        </section>

        <section className="section-heading" id="live-match">
          <div>
            <span className="eyebrow">MATCH CENTRE</span>
            <h2>Match Centre</h2>
          </div>

          <span className={`live-label status-${matchStatus}`}>
            ● {statusLabels[matchStatus] || "LOADING"}
          </span>
        </section>

        <section className="score-card">
          <div className="match-info">
            <span>INTERNATIONAL CRICKET • DEMO MATCH</span>
            <span className={`live-pill status-${matchStatus}`}>
              {statusLabels[matchStatus] || "LOADING"}
            </span>
          </div>

          <div className="teams">
            <div className="team">
              <div className="flag">🇮🇳</div>
              <h3>{match?.team1 || "India"}</h3>
            </div>

            <div className="score">
              <h2>
                {loading ? "--" : `${score.runs}/${score.wickets}`}
              </h2>

              <p>{overs} Overs</p>
              <span>VS</span>
            </div>

            <div className="team">
              <div className="flag">🇦🇺</div>
              <h3>{match?.team2 || "Australia"}</h3>
            </div>
          </div>

          <div className="match-footer">
            {loading
              ? "Loading match..."
              : `Run Rate: ${runRate} • ${connection}`}
          </div>
        </section>

        <section className="section-heading">
          <div>
            <span className="eyebrow">BALL BY BALL</span>
            <h2>Live Commentary</h2>
          </div>

          <span className="live-label">{connection}</span>
        </section>

        <section className="score-card">
          <p>{commentary}</p>
        </section>

        {/* ADMIN DASHBOARD */}
        {isAdmin && (
          <>
            <section className="section-heading" id="admin">
              <div>
                <span className="eyebrow">ADMINISTRATION</span>
                <h2>Admin Dashboard</h2>
              </div>

              <span className="live-label">● ADMIN ACCESS</span>
            </section>

            <section className="score-card admin-panel">
              <h3>Match Management</h3>

              <div className="admin-status">
                <span>Current match status</span>
                <strong className={`status-${matchStatus}`}>
                  {statusLabels[matchStatus] || "LOADING"}
                </strong>
              </div>

              <p>
                Use these controls to manage the demo match.
                Pausing stops new simulated deliveries. Resuming
                continues the match.
              </p>

              <div className="admin-actions">
                <button
                  className="admin-btn pause-btn"
                  onClick={() => updateMatchStatus("paused")}
                  disabled={
                    updatingStatus ||
                    matchStatus !== "live"
                  }
                >
                  {updatingStatus ? "Updating..." : "Pause Match"}
                </button>

                <button
                  className="admin-btn resume-btn"
                  onClick={() => updateMatchStatus("live")}
                  disabled={
                    updatingStatus ||
                    matchStatus !== "paused"
                  }
                >
                  {updatingStatus ? "Updating..." : "Resume Match"}
                </button>

                <button
                  className="admin-btn finish-btn"
                  onClick={() => updateMatchStatus("finished")}
                  disabled={
                    updatingStatus ||
                    matchStatus === "finished" ||
                    matchStatus === "loading"
                  }
                >
                  {updatingStatus ? "Updating..." : "Finish Match"}
                </button>
              </div>

              {adminMessage && (
                <p className="status-message">{adminMessage}</p>
              )}
            </section>
          </>
        )}

        <section className="section-heading" id="login">
          <div>
            <span className="eyebrow">
              {isAdmin ? "ADMIN ACCOUNT" : "FAN ACCOUNT"}
            </span>
            <h2>{user ? "Your Account" : "Fan Login"}</h2>
          </div>
        </section>

        <section className="score-card account-card">
          {user ? (
            <>
              <h3>Welcome, {user.name}!</h3>
              <p>{user.email}</p>
              <p>Account role: {user.role}</p>
              <p className="success-message">You are logged in.</p>

              <button className="secondary-btn" onClick={handleLogout}>
                Logout
              </button>
            </>
          ) : (
            <form onSubmit={handleLogin} className="login-form">
              <label>Email address</label>

              <input
                type="email"
                value={email}
                onChange={(event) => setEmail(event.target.value)}
                placeholder="Enter your registered email"
                required
              />

              <label>Password</label>

              <input
                type="password"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                placeholder="Enter your password"
                required
              />

              <button className="primary-btn" type="submit">
                Login
              </button>

              {loginMessage && (
                <p className="status-message">{loginMessage}</p>
              )}
            </form>
          )}
        </section>

        {/* FAN PREDICTIONS - HIDDEN FOR ADMIN */}
        {!isAdmin && (
          <>
            <section className="section-heading" id="predictions">
              <div>
                <span className="eyebrow">MAKE YOUR CALL</span>
                <h2>Fan Predictions</h2>
              </div>

              <span className="live-label">● INTERACTIVE</span>
            </section>

            <section className="score-card prediction-card">
              <h3>Predict the runs for the upcoming over</h3>

              <p className="prediction-info">
                {match
                  ? `Innings ${match.current_innings} • Upcoming Over ${upcomingOver}`
                  : "Loading match details..."}
              </p>

              <div className="bucket-options">
                {["0-5", "6-10", "11+"].map((bucket) => (
                  <button
                    key={bucket}
                    className={
                      selectedBucket === bucket
                        ? "bucket-btn selected"
                        : "bucket-btn"
                    }
                    onClick={() => setSelectedBucket(bucket)}
                    disabled={
                      submitting ||
                      matchStatus !== "live"
                    }
                  >
                    {bucket} runs
                  </button>
                ))}
              </div>

              <button
                className="primary-btn"
                onClick={submitPrediction}
                disabled={
                  submitting ||
                  loading ||
                  !match ||
                  matchStatus !== "live"
                }
              >
                {submitting ? "Submitting..." : "Submit Prediction"}
              </button>

              {predictionMessage && (
                <p className="status-message">{predictionMessage}</p>
              )}

              {!user && (
                <p className="prediction-info">
                  Please log in above to submit your prediction.
                </p>
              )}

              {matchStatus !== "live" && (
                <p className="prediction-info">
                  Predictions are available only when the match is live.
                </p>
              )}
            </section>
          </>
        )}

        <section className="section-heading" id="leaderboard">
          <div>
            <span className="eyebrow">TOP FANS</span>
            <h2>Leaderboard</h2>
          </div>

          <button className="secondary-btn" onClick={loadLeaderboard}>
            Refresh
          </button>
        </section>

        <section className="score-card">
          {leaderboard.length === 0 ? (
            <p>
              No leaderboard entries yet. Submit predictions to get started!
            </p>
          ) : (
            <div className="leaderboard-list">
              {leaderboard.map((entry, index) => (
                <div className="leaderboard-row" key={entry.name}>
                  <div className="leaderboard-player">
                    <strong>
                      #{entry.rank ?? index + 1} {entry.name}
                    </strong>

                    <span>
                      {entry.total_predictions ?? 0} total predictions
                    </span>

                    <span>
                      {entry.correct_predictions ?? 0} exact predictions
                    </span>
                  </div>

                  <strong className="leaderboard-points">
                    {entry.points} points
                  </strong>
                </div>
              ))}
            </div>
          )}
        </section>

        <section className="features">
          <div className="feature-card">
            <span>📊</span>
            <h3>Live Scoreboard</h3>
            <p>Follow every delivery and match statistic.</p>
          </div>

          <div className="feature-card">
            <span>🤖</span>
            <h3>AI Commentary</h3>
            <p>Get instant insights from every ball.</p>
          </div>

          <div className="feature-card">
            <span>🎯</span>
            <h3>Fan Predictions</h3>
            <p>Predict over scores and compete with fans.</p>
          </div>

          <div className="feature-card">
            <span>🏆</span>
            <h3>Leaderboard</h3>
            <p>Compete with other fans.</p>
          </div>
        </section>
      </main>

      <footer>© 2026 Krikbuzz Live · Built for cricket fans</footer>
    </div>
  );
}

export default App;
