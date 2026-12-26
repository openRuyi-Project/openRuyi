# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-workspace
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Workspace picker plugin: one WorkspacePicker registered into the sidebar and empty-state workspace slots
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:8bcb4ae67b03c122bf76612a351aece2808a550249c9003dfee95e4ec8cd2ec1
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-workspace/-/dsh-client-ui-workspace-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-workspace) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Workspace picker plugin: one WorkspacePicker registered into the sidebar and empty-state workspace slots

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-workspace/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-workspace/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-workspace

%changelog
%autochangelog
