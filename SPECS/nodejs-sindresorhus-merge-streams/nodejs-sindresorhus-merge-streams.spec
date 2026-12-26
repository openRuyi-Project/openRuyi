# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-sindresorhus-merge-streams
Version:        4.0.0
Release:        %autorelease
Summary:        Merge multiple streams into a unified stream
License:        MIT
URL:            sindresorhus/merge-streams
VCS:            git:sindresorhus/merge-streams.git
#!RemoteAsset:  sha256:b3245f0d2793295eec33a64e0af54499c6104912c9cedad81da59ee734f18e79
Source0:        https://registry.npmjs.org/@sindresorhus/merge-streams/-/merge-streams-4.0.0.tgz
Provides:       npm(@sindresorhus/merge-streams) = 4.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Merge multiple streams into a unified stream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@sindresorhus
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@sindresorhus/merge-streams/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@sindresorhus/merge-streams/package.json

%files
%{_prefix}/lib/node_modules/@sindresorhus/merge-streams

%changelog
%autochangelog
