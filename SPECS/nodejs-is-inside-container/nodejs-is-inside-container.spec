# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-inside-container
Version:        1.0.0
Release:        %autorelease
Summary:        Check if the process is running inside a container (Docker/Podman)
License:        MIT
URL:            sindresorhus/is-inside-container
VCS:            git:sindresorhus/is-inside-container.git
#!RemoteAsset:  sha256:713a0f2cc840a85509f376d8381fde6d7842fe537c99d03b2c1bf1327300db78
Source0:        https://registry.npmjs.org/is-inside-container/-/is-inside-container-1.0.0.tgz
Provides:       npm(is-inside-container) = 1.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(is-docker) = 3.0.0
Requires:       npm(is-docker) = 3.0.0

%description
Check if the process is running inside a container (Docker/Podman)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-inside-container/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-inside-container/package.json

%files
%{_prefix}/lib/node_modules/is-inside-container

%changelog
%autochangelog
