import { useParams } from "react-router-dom";

export default function Dashboard() {
  const { role } = useParams();

  return (
    <div className="text-gray-600">
      {role === "Admin" && (
        <div>
        <p className="mb-2">Manage users & update funds</p>
        <button className="bg-blue-500 text-white px-4 py-2 rounded-lg">Add User</button>
        <button className="bg-green-500 text-white px-4 py-2 rounded-lg ml-2">Update Fund</button>
      </div>
    )}

    {role === "Investor" && (
      <div>
        <p className="mb-2">Explore & invest in funds</p>
        <ul className="list-disc text-left ml-6">
          <li>View available funds</li>
          <li>Track returns</li>
          <li>Check portfolio</li>
        </ul>
      </div>
    )}

    {role === "Advisor" && (
      <div>
        <p className="mb-2">Give advice & upload reports</p>
        <button className="bg-purple-500 text-white px-4 py-2 rounded-lg">Upload Report</button>
        <button className="bg-yellow-500 text-white px-4 py-2 rounded-lg ml-2">Suggest Fund</button>
      </div>
    )}

    {role === "Analyst" && (
      <div>
        <p className="mb-2">Analyze data & trends</p>
        <ul className="list-disc text-left ml-6">
          <li>View performance charts</li>
          <li>Generate reports</li>
          <li>Predict growth trends</li>
        </ul>
      </div>
    )}
  </div>

  );
}
