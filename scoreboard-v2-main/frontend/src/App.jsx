// import { useEffect, useState } from "react";
// import {
//   MantineProvider,
//   Container,
//   Title,
//   Text,
//   Card,
//   Loader,
//   Stack,
//   Group,
//   Badge,
// } from "@mantine/core";
// import { TEAMS } from "./data/teams";
// import "flag-icons/css/flag-icons.min.css";
// import "./app.css";

// // helper: map full name from backend -> flag + shortName
// function getTeamInfo(name) {
//   const t = TEAMS.find((team) => team.name === name);
//   if (!t) {
//     return {
//       name: name || "TBD",
//       shortName: name ? String(name).slice(0, 3).toUpperCase() : "TBD",
//       flag: "",
//     };
//   }
//   return t;
// }

// function safeName(n) {
//   return n && String(n).trim() !== "" ? String(n) : "TBD";
// }

// function strikerSummary(m) {
//   const name = safeName(m.striker_name);
//   const runs = Number.isFinite(m.striker_runs) ? m.striker_runs : 0;
//   const balls = Number.isFinite(m.striker_balls) ? m.striker_balls : 0;
//   return { name, stats: `${runs} (${balls})` };
// }

// function nonStrikerSummary(m) {
//   const name = safeName(m.non_striker_name);
//   const runs = Number.isFinite(m.non_striker_runs) ? m.non_striker_runs : 0;
//   const balls = Number.isFinite(m.non_striker_balls) ? m.non_striker_balls : 0;
//   return { name, stats: `${runs} (${balls})` };
// }

// function bowlerSummary(m) {
//   const name = safeName(m.bowler_name);
//   const overs =
//     m.bowler_overs !== undefined && m.bowler_overs !== null
//       ? String(m.bowler_overs)
//       : "0.0";
//   const runs = Number.isFinite(m.bowler_runs) ? m.bowler_runs : 0;
//   const wickets = Number.isFinite(m.bowler_wickets) ? m.bowler_wickets : 0;
//   return { name, stats: `${overs} overs • ${runs}-${wickets}` };
// }

// function App() {
//   const [matches, setMatches] = useState([]);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState("");

//   useEffect(() => {
//     async function load() {
//       try {
//         const res = await fetch("http://127.0.0.1:8000/api/matches/");
//         if (!res.ok) {
//           throw new Error("Failed to fetch matches");
//         }
//         const data = await res.json();
//         setMatches(data);
//       } catch (err) {
//         setError(err.message);
//       } finally {
//         setLoading(false);
//       }
//     }
//     const refreshMatches = async () => {
//   const res = await fetch("http://127.0.0.1:8000/api/matches/");
//   const data = await res.json();
//   setMatches(data);
// };

//     load();
//   }, []);

//   if (loading)
//     return (
//       <MantineProvider>
//         <div className="app-bg">
//           <Container className="app-content app-container" py="xl">
//             <Loader size="lg" />
//             <Text mt="md">Loading matches...</Text>
//           </Container>
//         </div>
//       </MantineProvider>
//     );

//   if (error)
//     return (
//       <MantineProvider>
//         <div className="app-bg">
//           <Container className="app-content app-container" py="xl">
//             <Text color="red" size="lg">
//               Error: {error}
//             </Text>
//           </Container>
//         </div>
//       </MantineProvider>
//     );

//   return (
//     <MantineProvider>
//       <div className="app-bg">
//         <Container className="app-content app-container" py="xl">
//           <Title order={1} mb="xl" className="title-white">
//             Cricket Scoreboard
//           </Title>

//           {matches.length === 0 && <Text>No matches found.</Text>}

//           <Stack className="app-stack">
//             {matches.map((m) => {
//               const teamA = getTeamInfo(m.team_a_name);
//               const teamB = getTeamInfo(m.team_b_name);

//               const striker = strikerSummary(m);
//               const nonStriker = nonStrikerSummary(m);
//               const bowler = bowlerSummary(m);

//               return (
//                 <Card
//                   key={m.id}
//                   shadow="md"
//                   padding="lg"
//                   radius="md"
//                   withBorder
//                 >
//                   <Title order={3}>
//                     <span className={`fi fi-${teamA.flag} flag-icon`} />
//                     {teamA.shortName} ({teamA.name}) vs{" "}
//                     <span className={`fi fi-${teamB.flag} flag-icon`} />
//                     {teamB.shortName} ({teamB.name})
//                   </Title>

//                   <Text mt="sm" fw={500}>
//                     Status: {m.status || "TBD"}
//                   </Text>

//                   <Text mt="xs">
//                     <span className={`fi fi-${teamA.flag} flag-icon`} />
//                     {teamA.shortName}: <strong>{m.runs_team_a ?? 0}</strong> /{" "}
//                     {m.wickets_team_a ?? 0} in {m.overs_team_a ?? "0.0"} overs
//                   </Text>

//                   <Text mt="xs">
//                     <span className={`fi fi-${teamB.flag} flag-icon`} />
//                     {teamB.shortName}: <strong>{m.runs_team_b ?? 0}</strong> /{" "}
//                     {m.wickets_team_b ?? 0} in {m.overs_team_b ?? "0.0"} overs
//                   </Text>

//                   {/* --- BATTING + BOWLING (ALL THREE IN ONE ROW) --- */}
//                   {/* --- THREE-COLUMN CENTERED ROW: STRIKER | NON-STRIKER | BOWLER --- */}
//                   <div
//                     style={{
//                       marginTop: "1.4rem",
//                       display: "flex",
//                       flexDirection: "row",
//                       gap: "2.5rem",
//                       alignItems: "flex-start",
//                       justifyContent: "flex-start",
//                       flexWrap: "wrap",
//                     }}
//                   >
//                     {/* Striker */}
//                     <div
//                       style={{
//                         display: "flex",
//                         flexDirection: "column",
//                         minWidth: "140px",
//                         textAlign: "center",
//                         alignItems: "center",
//                       }}
//                     >
//                       <Badge
//                         variant="filled"
//                         color="blue"
//                         size="sm"
//                         style={{ marginBottom: 6 }}
//                       >
//                         Striker
//                       </Badge>
//                       <Text weight={600} style={{ textAlign: "center" }}>
//                         {striker.name}
//                       </Text>
//                       <Text
//                         size="sm"
//                         color="dimmed"
//                         style={{ textAlign: "center" }}
//                       >
//                         {striker.stats}
//                       </Text>
//                     </div>

//                     {/* Non-striker */}
//                     <div
//                       style={{
//                         display: "flex",
//                         flexDirection: "column",
//                         minWidth: "140px",
//                         textAlign: "center",
//                         alignItems: "center",
//                       }}
//                     >
//                       <Badge
//                         variant="outline"
//                         color="blue"
//                         size="sm"
//                         style={{ marginBottom: 6 }}
//                       >
//                         Non-striker
//                       </Badge>
//                       <Text weight={600} style={{ textAlign: "center" }}>
//                         {nonStriker.name}
//                       </Text>
//                       <Text
//                         size="sm"
//                         color="dimmed"
//                         style={{ textAlign: "center" }}
//                       >
//                         {nonStriker.stats}
//                       </Text>
//                     </div>

//                     {/* Bowler */}
//                     <div
//                       style={{
//                         display: "flex",
//                         flexDirection: "column",
//                         minWidth: "140px",
//                         textAlign: "center",
//                         alignItems: "center",
//                       }}
//                     >
//                       <Badge
//                         variant="light"
//                         color="green"
//                         size="sm"
//                         style={{ marginBottom: 6 }}
//                       >
//                         Bowler
//                       </Badge>
//                       <Text weight={600} style={{ textAlign: "center" }}>
//                         {bowler.name}
//                       </Text>
//                       <Text
//                         size="sm"
//                         color="dimmed"
//                         style={{ textAlign: "center" }}
//                       >
//                         {bowler.stats}
//                       </Text>
//                     </div>
//                   </div>
//                 </Card>
//               );
//             })}
//           </Stack>
//         </Container>
//       </div>
//     </MantineProvider>
//   );
// }

// export default App;





























// import { useEffect, useState } from "react";
// import {
//   MantineProvider,
//   Container,
//   Title,
//   Text,
//   Card,
//   Loader,
//   Stack,
//   Group,
//   Badge,
// } from "@mantine/core";
// import { TEAMS } from "./data/teams";
// import "flag-icons/css/flag-icons.min.css";
// import "./app.css";

// function getTeamInfo(name) {
//   const t = TEAMS.find((team) => team.name === name);
//   if (!t) {
//     return {
//       name: name || "TBD",
//       shortName: name ? String(name).slice(0, 3).toUpperCase() : "TBD",
//       flag: "",
//     };
//   }
//   return t;
// }

// function safeName(n) {
//   return n && String(n).trim() !== "" ? String(n) : "TBD";
// }

// function strikerSummary(m) {
//   const name = safeName(m.striker_name);
//   const runs = Number.isFinite(m.striker_runs) ? m.striker_runs : 0;
//   const balls = Number.isFinite(m.striker_balls) ? m.striker_balls : 0;
//   return { name, stats: `${runs} (${balls})` };
// }

// function nonStrikerSummary(m) {
//   const name = safeName(m.non_striker_name);
//   const runs = Number.isFinite(m.non_striker_runs) ? m.non_striker_runs : 0;
//   const balls = Number.isFinite(m.non_striker_balls) ? m.non_striker_balls : 0;
//   return { name, stats: `${runs} (${balls})` };
// }

// function bowlerSummary(m) {
//   const name = safeName(m.bowler_name);
//   const overs =
//     m.bowler_overs !== undefined && m.bowler_overs !== null
//       ? String(m.bowler_overs)
//       : "0.0";
//   const runs = Number.isFinite(m.bowler_runs) ? m.bowler_runs : 0;
//   const wickets = Number.isFinite(m.bowler_wickets) ? m.bowler_wickets : 0;
//   return { name, stats: `${overs} overs • ${runs}-${wickets}` };
// }

// function App() {
//   const [matches, setMatches] = useState([]);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState("");

//   const refreshMatches = async () => {
//     const res = await fetch("http://127.0.0.1:8000/api/matches/");
//     const data = await res.json();
//     setMatches(data);
//   };

//   const scoreRun = async (id, value) => {
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/add_run/`, {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({ runs: value }),
//     });
//     refreshMatches();
//   };

//   const handleWicket = async (id) => {
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/wicket/`, {
//       method: "POST",
//     });
//     refreshMatches();
//   };

//   const addExtra = async (id, runs) => {
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/extra/`, {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({ runs }),
//     });
//     refreshMatches();
//   };

//   const endOver = async (id) => {
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/end_over/`, {
//       method: "POST",
//     });
//     refreshMatches();
//   };

//   const changeStriker = async (id) => {
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/change_striker/`, {
//       method: "POST",
//     });
//     refreshMatches();
//   };

//   const changeBowler = async (id, name) => {
//     if (!name) return;
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/change_bowler/`, {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({ bowler_name: name }),
//     });
//     refreshMatches();
//   };

//   const startSecondInnings = async (id) => {
//     await fetch(`http://127.0.0.1:8000/api/matches/${id}/start_second_innings/`, {
//       method: "POST",
//     });
//     refreshMatches();
//   };

//   useEffect(() => {
//     async function load() {
//       try {
//         const res = await fetch("http://127.0.0.1:8000/api/matches/");
//         if (!res.ok) throw new Error("Failed to fetch matches");
//         const data = await res.json();
//         setMatches(data);
//       } catch (err) {
//         setError(err.message);
//       } finally {
//         setLoading(false);
//       }
//     }

//     load();
//   }, []);

//   if (loading)
//     return (
//       <MantineProvider>
//         <div className="app-bg">
//           <Container className="app-content app-container" py="xl">
//             <Loader size="lg" />
//             <Text mt="md">Loading matches...</Text>
//           </Container>
//         </div>
//       </MantineProvider>
//     );

//   if (error)
//     return (
//       <MantineProvider>
//         <div className="app-bg">
//           <Container className="app-content app-container" py="xl">
//             <Text color="red" size="lg">
//               Error: {error}
//             </Text>
//           </Container>
//         </div>
//       </MantineProvider>
//     );

//   return (
//     <MantineProvider>
//       <div className="app-bg">
//         <Container className="app-content app-container" py="xl">
//           <Title order={1} mb="xl" className="title-white">
//             Cricket Scoreboard
//           </Title>

//           {matches.length === 0 && <Text>No matches found.</Text>}

//           <Stack className="app-stack">
//             {matches.map((m) => {
//               const teamA = getTeamInfo(m.team_a_name);
//               const teamB = getTeamInfo(m.team_b_name);

//               const striker = strikerSummary(m);
//               const nonStriker = nonStrikerSummary(m);
//               const bowler = bowlerSummary(m);

//               return (
//                 <Card key={m.id} shadow="md" padding="lg" radius="md" withBorder>
//                   <Title order={3}>
//                     <span className={`fi fi-${teamA.flag} flag-icon`} />
//                     {teamA.shortName} ({teamA.name}) vs{" "}
//                     <span className={`fi fi-${teamB.flag} flag-icon`} />
//                     {teamB.shortName} ({teamB.name})
//                   </Title>

//                   <Text mt="sm" fw={500}>
//                     Status: {m.status || "TBD"}
//                   </Text>
//                   <Text mt="xs" fw={600} color="blue">
//                    Batting: {m.batting_team}
//                    </Text>

//                    <Text mt="xs" fw={600} color="green">
//   Bowling: {m.bowling_team}
//                    </Text>


//                   <Text mt="xs">
//                     <span className={`fi fi-${teamA.flag} flag-icon`} />
//                     {teamA.shortName}: <strong>{m.runs_team_a}</strong> /{" "}
//                     {m.wickets_team_a} in {m.overs_team_a} overs
//                   </Text>

//                   <Text mt="xs">
//                     <span className={`fi fi-${teamB.flag} flag-icon`} />
//                     {teamB.shortName}: <strong>{m.runs_team_b}</strong> /{" "}
//                     {m.wickets_team_b} in {m.overs_team_b} overs
//                   </Text>

//                   <div
//                     style={{
//                       marginTop: "1.4rem",
//                       display: "flex",
//                       flexDirection: "row",
//                       gap: "2.5rem",
//                       alignItems: "flex-start",
//                       flexWrap: "wrap",
//                     }}
//                   >
//                     <div style={{ textAlign: "center", minWidth: "140px" }}>
//                       <Badge variant="filled" color="blue" size="sm">
//                         Striker
//                       </Badge>
//                       <Text fw={600}>{striker.name}</Text>
//                       <Text size="sm" color="dimmed">
//                         {striker.stats}
//                       </Text>
//                     </div>

//                     <div style={{ textAlign: "center", minWidth: "140px" }}>
//                       <Badge variant="outline" color="blue" size="sm">
//                         Non-striker
//                       </Badge>
//                       <Text fw={600}>{nonStriker.name}</Text>
//                       <Text size="sm" color="dimmed">
//                         {nonStriker.stats}
//                       </Text>
//                     </div>

//                     <div style={{ textAlign: "center", minWidth: "140px" }}>
//                       <Badge variant="light" color="green" size="sm">
//                         Bowler
//                       </Badge>
//                       <Text fw={600}>{bowler.name}</Text>
//                       <Text size="sm" color="dimmed">
//                         {bowler.stats}
//                       </Text>
//                     </div>
//                   </div>

//                   {/* FULL SCORING BUTTONS PANEL */}
//                   <Group mt="lg" grow>
//                     <button className="score-btn" onClick={() => scoreRun(m.id, 1)}>+1</button>
//                     <button className="score-btn" onClick={() => scoreRun(m.id, 2)}>+2</button>
//                     <button className="score-btn" onClick={() => scoreRun(m.id, 3)}>+3</button>
//                     <button className="score-btn" onClick={() => scoreRun(m.id, 4)}>Four</button>
//                     <button className="score-btn" onClick={() => scoreRun(m.id, 6)}>Six</button>
//                     <button className="score-btn wicket-btn" onClick={() => handleWicket(m.id)}>
//                       Wicket
//                     </button>
//                   </Group>

//                   <Group mt="md" grow>
//                     <button className="score-btn" onClick={() => addExtra(m.id, 1)}>Wide</button>
//                     <button className="score-btn" onClick={() => addExtra(m.id, 1)}>No Ball</button>
//                     <button className="score-btn" onClick={() => endOver(m.id)}>End Over</button>
//                   </Group>

//                   <Group mt="md" grow>
//                     <button className="score-btn" onClick={() => changeStriker(m.id)}>
//                       Change Striker
//                     </button>
//                     <button
//                       className="score-btn"
//                       onClick={() => changeBowler(m.id, prompt("Enter bowler name"))}
//                     >
//                       Change Bowler
//                     </button>
//                     <button className="score-btn" onClick={() => startSecondInnings(m.id)}>
//                       Start 2nd Innings
//                     </button>
//                   </Group>
//                 </Card>
//               );
//             })}
//           </Stack>
//         </Container>
//       </div>
//     </MantineProvider>
//   );
// }

// export default App;










































// import { useEffect, useState } from "react";
// import {
//   MantineProvider,
//   Container,
//   Title,
//   Text,
//   Card,
//   Loader,
//   Stack,
//   Divider,
// } from "@mantine/core";

// const API = "http://127.0.0.1:8000";

// function App() {
//   const [matches, setMatches] = useState([]);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState("");

//   useEffect(() => {
//     async function loadMatches() {
//       try {
//         const res = await fetch(`${API}/matches/`);
//         if (!res.ok) throw new Error("Failed to fetch matches");
//         const data = await res.json();
//         console.log("MATCHES FROM BACKEND:", data); // debug
//         setMatches(data);
//       } catch (err) {
//         setError(err.message);
//       } finally {
//         setLoading(false);
//       }
//     }

//     loadMatches();
//   }, []);

//   if (loading) {
//     return (
//       <MantineProvider>
//         <Container py="xl" style={{ textAlign: "center" }}>
//           <Loader size="lg" />
//           <Text mt="md">Loading matches…</Text>
//         </Container>
//       </MantineProvider>
//     );
//   }

//   if (error) {
//     return (
//       <MantineProvider>
//         <Container py="xl">
//           <Text color="red" size="lg">
//             Error: {error}
//           </Text>
//         </Container>
//       </MantineProvider>
//     );
//   }

//   return (
//     <MantineProvider>
//       <Container py="xl">
//         <Title order={1} mb="xl">
//           Cricket Scoreboard
//         </Title>

//         {matches.length === 0 && <Text>No matches found.</Text>}

//         <Stack>
//           {matches.map((m) => (
//             <Card key={m.id} shadow="md" padding="lg" withBorder>
//               <Title order={3}>
//                 {m.team_a_name} vs {m.team_b_name}
//               </Title>

//               <Divider my="sm" />

//               <Text>
//                 <strong>Match Type:</strong> {m.match_type}
//               </Text>

//               <Text>
//                 <strong>Status:</strong> {m.status}
//               </Text>

//               <Text>
//                 <strong>Overs Limit:</strong> {m.overs_limit}
//               </Text>

//               <Text>
//                 <strong>Current Innings:</strong> {m.current_innings}
//               </Text>

//               <Text>
//                 <strong>Toss Winner:</strong>{" "}
//                 {m.toss_winner_name || "Not decided"}
//               </Text>

//               <Text>
//                 <strong>Toss Decision:</strong>{" "}
//                 {m.toss_decision || "—"}
//               </Text>

//               <Text>
//                 <strong>Venue:</strong> {m.venue || "—"}
//               </Text>

//               <Text size="sm" color="dimmed" mt="sm">
//                 Created at: {new Date(m.created_at).toLocaleString()}
//               </Text>
//             </Card>
//           ))}
//         </Stack>
//       </Container>
//     </MantineProvider>
//   );
// }

// export default App;






























import { useEffect, useState } from "react";
import {
  MantineProvider,
  Container,
  Title,
  Text,
  Card,
  Loader,
  Stack,
  Group,
  Button,
  Divider,
} from "@mantine/core";

const API = "http://127.0.0.1:8000/api";

function App() {
  const [matches, setMatches] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadMatches = async () => {
    try {
      const res = await fetch(`${API}/match-list/`);
      if (!res.ok) throw new Error("Failed to fetch matches");
      const data = await res.json();
      setMatches(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadMatches();
  }, []);

  const action = async (id, url, body = {}) => {
    await fetch(`${API}/matches/${id}/${url}/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    loadMatches();
  };

  if (loading) {
    return (
      <MantineProvider>
        <Container py="xl" style={{ textAlign: "center" }}>
          <Loader size="lg" />
          <Text mt="md">Loading matches…</Text>
        </Container>
      </MantineProvider>
    );
  }

  if (error) {
    return (
      <MantineProvider>
        <Container py="xl">
          <Text color="red" size="lg">
            Error: {error}
          </Text>
        </Container>
      </MantineProvider>
    );
  }

  return (
    <MantineProvider>
      <Container py="xl">
        <Title order={1} mb="xl">
          Live Cricket Scoreboard
        </Title>

        <Stack>
          {matches.map((m) => {
            const innings = m.innings?.[m.innings.length - 1];

            return (
              <Card key={m.id} shadow="md" padding="lg" withBorder>
                <Title order={3}>
                  {m.team_a_name} vs {m.team_b_name}
                </Title>

                <Divider my="sm" />

                <Text>
                  <strong>Status:</strong> {m.status}
                </Text>

                {innings && (
                  <>
                    <Text mt="sm">
                      <strong>Batting:</strong>{" "}
                      {innings.batting_team_name}
                    </Text>
                    <Text>
                      <strong>Bowling:</strong>{" "}
                      {innings.bowling_team_name}
                    </Text>

                    <Text mt="sm" size="lg">
                      <strong>
                        {innings.runs}/{innings.wickets}
                      </strong>{" "}
                      ({innings.overs} overs)
                    </Text>

                    <Divider my="sm" />

                    <Text>
                      <strong>Striker:</strong>{" "}
                      {innings.striker_name || "—"}
                    </Text>
                    <Text>
                      <strong>Non-Striker:</strong>{" "}
                      {innings.non_striker_name || "—"}
                    </Text>
                    <Text>
                      <strong>Bowler:</strong>{" "}
                      {innings.current_bowler_name || "—"}
                    </Text>

                    <Divider my="sm" />

                    {/* SCORING BUTTONS */}
                    <Group grow>
                      <Button onClick={() => action(m.id, "dot_ball")}>
                        Dot
                      </Button>
                      <Button onClick={() => action(m.id, "add_ball", { runs: 1 })}>
                        +1
                      </Button>
                      <Button onClick={() => action(m.id, "add_ball", { runs: 2 })}>
                        +2
                      </Button>
                      <Button onClick={() => action(m.id, "add_ball", { runs: 4 })}>
                        4
                      </Button>
                      <Button onClick={() => action(m.id, "add_ball", { runs: 6 })}>
                        6
                      </Button>
                    </Group>

                    <Group grow mt="sm">
                      <Button
                        color="orange"
                        onClick={() =>
                          action(m.id, "extra", {
                            extra_type: "wide",
                            runs: 1,
                          })
                        }
                      >
                        Wide
                      </Button>
                      <Button
                        color="orange"
                        onClick={() =>
                          action(m.id, "extra", {
                            extra_type: "noball",
                            runs: 1,
                          })
                        }
                      >
                        No-Ball
                      </Button>
                      <Button
                        color="orange"
                        onClick={() =>
                          action(m.id, "extra", {
                            extra_type: "legbye",
                            runs: 1,
                          })
                        }
                      >
                        Leg-Bye
                      </Button>
                    </Group>

                    <Group grow mt="sm">
                      <Button
                        color="red"
                        onClick={() => action(m.id, "wicket")}
                      >
                        Wicket
                      </Button>
                      <Button
                        onClick={() => action(m.id, "change_striker")}
                      >
                        Change Striker
                      </Button>
                      <Button
                        onClick={() => {
                          const bowlerId = prompt("Enter Bowler ID");
                          if (bowlerId)
                            action(m.id, "change_bowler", {
                              bowler_id: bowlerId,
                            });
                        }}
                      >
                        Change Bowler
                      </Button>
                    </Group>
                  </>
                )}
              </Card>
            );
          })}
        </Stack>
      </Container>
    </MantineProvider>
  );
}

export default App;

