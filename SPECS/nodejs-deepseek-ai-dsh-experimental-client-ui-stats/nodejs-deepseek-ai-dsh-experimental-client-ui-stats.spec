# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-client-ui-stats
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Per-turn and per-step context, timing, cache, and tool-cost table contributed as an experimental conversation View
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:d35cfdb39f0023afca941f7e0c30167f2623f36d465af983f585c0dd68bb0c42
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-client-ui-stats/-/dsh-experimental-client-ui-stats-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-client-ui-stats) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Per-turn and per-step context, timing, cache, and tool-cost table contributed as an experimental conversation View

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-stats/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-stats/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-client-ui-stats

%changelog
%autochangelog
