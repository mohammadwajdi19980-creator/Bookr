package com.bookr.prototype;

public record ScreenSpec(int number, String name, String slug) {
    @Override
    public String toString() {
        return String.format("%02d. %s", number, name);
    }
}
