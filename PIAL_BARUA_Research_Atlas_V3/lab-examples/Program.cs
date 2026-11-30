// C# / .NET 8+: optional illustrative console experiment, not a browser backend.
record Region(double Carbon, double DeadlineSlack);
static class Program {
    static double Score(Region r) {
        if (r.Carbon < 0 || r.DeadlineSlack < 0 || r.DeadlineSlack > 1)
            throw new ArgumentException("Invalid synthetic input");
        double clean = 1 - Math.Min(r.Carbon / 800.0, 1);
        return 0.65 * clean + 0.35 * r.DeadlineSlack;
    }
    static void Main() => Console.WriteLine($"Illustrative C# score: {Score(new Region(240, 0.7)):F3}");
}
