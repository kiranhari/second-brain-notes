public class QuickUnionUF
{
    private int[] id;
    private int count;

    public QuickUnionUF(int n)
    {
        count = n;
        id = new int[n];
        for (int i = 0; i < n; i++)
            id[i] = i;
    }

    public int count() { return count; }

    public int find(int p)
    {
        while (p != id[p]) p = id[p];
        return p;
    }

    public boolean connected(int p, int q) { return find(p) == find(q); }

    public void union(int p, int q)
    {
        int pRoot = find(p);
        int qRoot = find(q);
        if (pRoot == qRoot) return;
        id[pRoot] = qRoot;
        count--;
    }

    public int height(int p)
    {
        int depth = 0;
        while (p != id[p]) { p = id[p]; depth++; }
        return depth;
    }
}
