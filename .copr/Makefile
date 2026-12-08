srpm:
	dnf -y install git rpm-build
	git config --global --add safe.directory "*"
	mkdir -p /tmp/src
	V=$$(sed -n "s/^Version: *//p" nobara-classic-theme.spec) && git archive --prefix=nobara-classic-theme-$$V/ -o /tmp/src/nobara-classic-theme-$$V.tar.gz HEAD
	rpmbuild -bs --define "_sourcedir /tmp/src" --define "_srcrpmdir $(outdir)" nobara-classic-theme.spec
