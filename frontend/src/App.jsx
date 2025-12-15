import { useEffect, useState } from "react";
import "./App.css";

export default function App() {
  const [recipes, setRecipes] = useState([]);
  const [selected, setSelected] = useState(null);
  const [filters, setFilters] = useState({
    title: "",
    cuisine: "",
    ratingType: "",
    ratingValue: "",
    totalTime: ""
  });
  const [showTime, setShowTime] = useState(false);

  const fetchRecipes = async () => {
    let url = "http://localhost:5000/recipes";

    if (
      filters.title ||
      filters.cuisine ||
      filters.ratingValue ||
      filters.totalTime
    ) {
      url = "http://localhost:5000/recipes/search?";
      if (filters.title) url += "title=" + filters.title + "&";
      if (filters.cuisine) url += "cuisine=" + filters.cuisine + "&";

      if (filters.ratingValue && filters.ratingType) {
        url += `rating_${filters.ratingType}=${filters.ratingValue}&`;
      }

      if (filters.totalTime) {
        url += "total_time_eq=" + filters.totalTime + "&";
      }
    }

    try {
      const response = await fetch(url);
      const data = await response.json();
      setRecipes(data.recipes || []);
    } catch (err) {
      setRecipes([]);
    }
  };

  useEffect(() => {
    fetchRecipes();
  }, []);

  return (
    <div className="app">
      <h2>Recipe Finder</h2>

      <div className="filters">
        <input
          placeholder="Title"
          value={filters.title}
          onChange={(e) =>
            setFilters({ ...filters, title: e.target.value })
          }
        />

        <input
          placeholder="Cuisine"
          value={filters.cuisine}
          onChange={(e) =>
            setFilters({ ...filters, cuisine: e.target.value })
          }
        />

        <select
          value={filters.ratingType}
          onChange={(e) =>
            setFilters({ ...filters, ratingType: e.target.value })
          }
        >
          <option value="">Rating</option>
          <option value="gt">Greater than</option>
          <option value="lt">Less than</option>
        </select>

        <input
          type="number"
          placeholder="Rating value"
          value={filters.ratingValue}
          onChange={(e) =>
            setFilters({ ...filters, ratingValue: e.target.value })
          }
        />

        <input
          placeholder="Total Time"
          value={filters.totalTime}
          onChange={(e) =>
            setFilters({ ...filters, totalTime: e.target.value })
          }
        />

        <button onClick={fetchRecipes}>Search</button>
      </div>

      <table border="1" width="100%" cellPadding="8">
        <thead>
          <tr>
            <th>Title</th>
            <th>Cuisine</th>
            <th>Rating</th>
            <th>Total Time (mins)</th>
            <th>Serves</th>
            <th>Click here</th>
          </tr>
        </thead>
        <tbody>
          {recipes.map((r) => (
            <tr key={r.id}>
              <td className="title-cell">
                {r.title}
              </td>
              <td>{r.cuisine}</td>
              <td>{r.rating ?? "N/A"}</td>
              <td>{r.total_time}</td>
              <td>{r.serves}</td>
              <td 
                className="click-here"
                onClick={() => {
                  setSelected(r);
                  setShowTime(false);
                }}
              >
                Click here
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {selected && (
        <>
          <div
            onClick={() => setSelected(null)}
            className="drawer-overlay"
          />

          <div className="drawer">
            <h3>
              {selected.title} - {selected.cuisine}
            </h3>

            <p>
              <b>Description:</b> {selected.description || "N/A"}
            </p>

            <p>
              <b>Total Time:</b> {selected.total_time} min{" "}
              <button onClick={() => setShowTime(!showTime)}>+</button>
            </p>

            {showTime && (
              <>
                <p>Prep Time: {selected.prep_time} min</p>
                <p>Cook Time: {selected.cook_time} min</p>
              </>
            )}

            {selected.nutrients && (
              <>
                <h4>Nutrition</h4>
                <table border="1" width="100%" cellPadding="6">
                  <tbody>
                    <tr><td>Calories</td><td>{selected.nutrients.calories}</td></tr>
                    <tr><td>Carbohydrate</td><td>{selected.nutrients.carbohydrateContent}</td></tr>
                    <tr><td>Cholesterol</td><td>{selected.nutrients.cholesterolContent}</td></tr>
                    <tr><td>Fiber</td><td>{selected.nutrients.fiberContent}</td></tr>
                    <tr><td>Protein</td><td>{selected.nutrients.proteinContent}</td></tr>
                    <tr><td>Saturated Fat</td><td>{selected.nutrients.saturatedFatContent}</td></tr>
                    <tr><td>Sodium</td><td>{selected.nutrients.sodiumContent}</td></tr>
                    <tr><td>Sugar</td><td>{selected.nutrients.sugarContent}</td></tr>
                    <tr><td>Fat</td><td>{selected.nutrients.fatContent}</td></tr>
                  </tbody>
                </table>
              </>
            )}
          </div>
        </>
      )}
    </div>
  );
}
