// Demo client showing LIFO (MyStack) vs FIFO (MyQueue) order for the same input.
public class StackQueueDemo {
    public static void main(String[] args) {
        String[] words = {"to", "be", "or", "not", "to", "be"};

        MyStack<String> stack = new MyStack<>();
        MyQueue<String> queue = new MyQueue<>();
        for (String w : words) {
            stack.push(w);
            queue.enqueue(w);
        }

        StdOut.print("Stack (LIFO) iteration: ");
        for (String s : stack) StdOut.print(s + " ");
        StdOut.println();

        StdOut.print("Queue (FIFO) iteration: ");
        for (String s : queue) StdOut.print(s + " ");
        StdOut.println();
    }
}
