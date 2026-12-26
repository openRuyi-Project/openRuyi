# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-subagent-fork-in-process
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        In-process fork subagent backend: runs a child agent seeded with a prefix of the parent's log
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5bdc8158ba99495001781c9dba5cde3e5cbbf5e4b3c3c4c8d53cbdd959c0b625
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-subagent-fork-in-process/-/dsh-subagent-fork-in-process-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-subagent-fork-in-process) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-subagent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-subagent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
In-process fork subagent backend: runs a child agent seeded with a prefix of the parent's log

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-subagent-fork-in-process/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-subagent-fork-in-process/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-subagent-fork-in-process

%changelog
%autochangelog
