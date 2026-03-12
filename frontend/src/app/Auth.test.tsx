import { render, screen, waitFor, fireEvent } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import Home from "./page";

describe("Authentication flow", () => {
  beforeEach(() => {
    global.fetch = vi.fn();
  });

  afterEach(() => {
    vi.resetAllMocks();
  });

  it("shows login form initially and allows successful login", async () => {
    // first call for useEffect session check: not logged in
    (global.fetch as any).mockResolvedValueOnce({ status: 401 });
    // second call for login POST
    (global.fetch as any).mockResolvedValueOnce({ ok: true, status: 200 });

    render(<Home />);
    expect(screen.getByText(/sign in to access your board/i)).toBeInTheDocument();

    await userEvent.type(screen.getByLabelText(/username/i), "user");
    await userEvent.type(screen.getByLabelText(/password/i), "password");
    await userEvent.click(screen.getByRole("button", { name: /sign in/i }));

    await waitFor(() => {
      expect(screen.getByRole("button", { name: /logout/i })).toBeInTheDocument();
    });
  });

  it("shows error on invalid credentials", async () => {
    // initial session check returns 401
    (global.fetch as any).mockResolvedValueOnce({ status: 401 });
    // login attempt returns failure
    (global.fetch as any).mockResolvedValueOnce({ ok: false, status: 401 });

    render(<Home />);
    await userEvent.type(screen.getByLabelText(/username/i), "wrong");
    await userEvent.type(screen.getByLabelText(/password/i), "wrong");
    await userEvent.click(screen.getByRole("button", { name: /sign in/i }));

    expect(await screen.findByText(/invalid credentials/i)).toBeInTheDocument();
  });

  it("logs out when logout button clicked", async () => {
    // start logged in
    (global.fetch as any).mockResolvedValueOnce({ status: 200 });
    render(<Home />);

    // wait until logout button appears
    await waitFor(() => {
      expect(screen.getByRole("button", { name: /logout/i })).toBeInTheDocument();
    });

    // prepare logout response
    (global.fetch as any).mockResolvedValueOnce({ ok: true });
    await userEvent.click(screen.getByRole("button", { name: /logout/i }));

    expect(screen.getByText(/sign in to access your board/i)).toBeInTheDocument();
  });
});