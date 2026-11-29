%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: collectd_exporter
Version: 0.7.1
Release: 2%{?dist}
Summary: Prometheus exporter for collectd metrics
License: ASL 2.0
URL:     https://github.com/prometheus/collectd_exporter

Source0: https://github.com/prometheus/collectd_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Collectd stats exporter for Prometheus. It accepts collectd's binary network
protocol as sent by collectd's network plugin and metrics in JSON format via
HTTP POST as sent by collectd's write_http plugin, and transforms and exposes
them for consumption by Prometheus.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.7.1-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Normalize spec summary and changelog
* Tue Mar 31 2026 Ivan Garcia <igarcia@cloudox.org> - 0.7.1-1
- Initial packaging for the 0.7.1 branch
