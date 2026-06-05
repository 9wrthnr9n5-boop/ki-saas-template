const services = [
  { label: "API", value: "FastAPI", detail: "GET /health" },
  { label: "Web", value: "Next.js", detail: "TypeScript app router" },
  { label: "Worker", value: "Python", detail: "Background jobs base" },
  { label: "Data", value: "Postgres + Redis", detail: "State, cache, queue" },
];

export default function Home() {
  return (
    <main className="pageShell">
      <section className="intro">
        <p className="eyebrow">Reusable SaaS starter</p>
        <h1>KI SaaS Template</h1>
        <p className="introText">
          A compact foundation for GMP-KI, RideIQ, and future KI-supported SaaS
          products.
        </p>
      </section>

      <section className="serviceGrid" aria-label="Template services">
        {services.map((service) => (
          <article className="serviceCard" key={service.label}>
            <span>{service.label}</span>
            <strong>{service.value}</strong>
            <p>{service.detail}</p>
          </article>
        ))}
      </section>
    </main>
  );
}
