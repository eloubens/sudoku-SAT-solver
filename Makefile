# make executables runnable
all:
	chmod +x sud2sat sat2sud sud2sat1 sat2sud1

# return successfully on "clean" command; nothing to cleanup
clean:
	@true