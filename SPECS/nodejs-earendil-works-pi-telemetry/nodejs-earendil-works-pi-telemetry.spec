# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-earendil-works-pi-telemetry
Version:        1.11.0
Release:        %autorelease
Summary:        Vendor-neutral telemetry contracts and typed schema utilities for pi
License:        MIT
URL:            https://github.com/earendil-works/pi
VCS:            git:https://github.com/earendil-works/pi.git
#!RemoteAsset:  sha256:a775ba97c42233fa45a0ff513eb53a2d2cf998600e5eb2d62fb399891db50f50
Source0:        https://registry.npmjs.org/@earendil-works/pi-telemetry/-/pi-telemetry-1.11.0.tgz
Provides:       npm(@earendil-works/pi-telemetry) = 1.11.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Vendor-neutral telemetry contracts and typed schema utilities for pi

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-telemetry/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-telemetry/package.json

%files
%{_prefix}/lib/node_modules/@earendil-works/pi-telemetry

%changelog
%autochangelog
